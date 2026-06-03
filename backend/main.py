import os
import requests
import json
import logging
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ImagePayload(BaseModel):
    image_base64: str
    item_count: int | None = None
    item_weight_g: float | None = None

@app.post("/api/analyze-food")
async def analyze_food(payload: ImagePayload):
    api_key = os.getenv("NVIDIA_API_KEY")
    if not api_key:
        logger.error("NVIDIA API key missing")
        raise HTTPException(status_code=500, detail="API key missing")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Accept": "application/json"
    }

    invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"

    weight_instruction = "Estimate a standard, realistic portion weight (in grams) for what is shown."
    count_instruction = ""
    
    if payload.item_count:
        count_instruction = f"CRITICAL: The user specified there are exactly {payload.item_count} items. Base your calculations on this quantity."
    if payload.item_weight_g:
        weight_instruction = f"CRITICAL: The user specified the food weighs EXACTLY {payload.item_weight_g} grams. You MUST set 'estimated_weight_g' to {payload.item_weight_g} in your JSON response and calculate all calories/macros based strictly on {payload.item_weight_g}g."

    prompt = f"""
    You are an expert nutritionist. Analyze this food image carefully.
    Identify the exact food items visible.
    
    {count_instruction}
    {weight_instruction}
    
    Provide highly accurate nutritional values for the specified or estimated weight.
    
    CRITICAL INSTRUCTION: You MUST format your ENTIRE response as a valid JSON object. DO NOT include any conversational text, explanations, or markdown formatting. Start your response with {{ and end with }}. Use the following schema exactly:
    {{
      "food_identified": "string",
      "estimated_weight_g": number,
      "calories": number,
      "macros": {{
        "carbs_g": number,
        "protein_g": number,
        "fats_g": number,
        "saturated_fats_g": number,
        "unsaturated_fats_g": number
      }},
      "micronutrients": {{
        "sodium_mg": number,
        "potassium_mg": number,
        "fiber_g": number,
        "sugar_g": number
      }},
      "vitamins_minerals": {{
        "vitamin_a_pct": number,
        "vitamin_c_pct": number,
        "iron_pct": number,
        "calcium_pct": number
      }},
      "confidence_score_pct": number
    }}
    """

    data = {
        "model": "meta/llama-3.2-11b-vision-instruct",
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": prompt
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"{payload.image_base64}"
                        }
                    }
                ]
            }
        ],
        "max_tokens": 1024,
        "temperature": 0.00,
        "top_p": 1.0,
        "stream": False
    }

    try:
        logger.info("Sending request to Nvidia API...")
        response = requests.post(invoke_url, headers=headers, json=data)
        logger.info(f"Nvidia API response status: {response.status_code}")
        
        if response.status_code != 200:
            logger.error(f"Error from Nvidia API: {response.text}")
            raise HTTPException(status_code=response.status_code, detail=f"Nvidia API Error: {response.text}")
            
        response_json = response.json()
        content = response_json["choices"][0]["message"]["content"]
        
        import re
        content = content.replace("```json", "").replace("```", "").strip()
        match = re.search(r'\{.*\}', content, re.DOTALL)
        if match:
            content = match.group(0)
        
        parsed_data = json.loads(content)
        return parsed_data
        
    except requests.exceptions.RequestException as e:
        logger.error(f"Request failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Request to AI failed: {str(e)}")
    except json.JSONDecodeError as e:
        logger.error(f"Failed to parse AI JSON response: {content}")
        raise HTTPException(status_code=500, detail=f"AI failed to return JSON. Here is what it said:\n\n{content}")
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Unexpected error: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
