import os
import requests
from dotenv import load_dotenv

load_dotenv(r'c:\Users\arshd\OneDrive\Desktop\github project\calorie tracker\backend\.env')

api_key = os.getenv("NVIDIA_API_KEY")
headers = {
    "Authorization": f"Bearer {api_key}",
    "Accept": "application/json"
}

invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"
prompt = "Analyze this food and output ONLY valid JSON format. { 'calories': 100 }"

dummy_img = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="

data = {
    "model": "meta/llama-3.2-11b-vision-instruct",
    "messages": [
        {
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": dummy_img}}
            ]
        }
    ],
    "max_tokens": 1024,
    "temperature": 0.0,
    "response_format": {"type": "json_object"}
}

response = requests.post(invoke_url, headers=headers, json=data)
print(response.status_code)
print(response.text)
