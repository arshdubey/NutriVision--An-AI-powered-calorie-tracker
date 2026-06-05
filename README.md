# NutriVision - AI Calorie & Macro Tracker

NutriVision is an intelligent, full-stack web application that allows users to seamlessly track their daily food intake by simply snapping or uploading a photo. Powered by a cutting-edge multimodal Vision-Language Model, it instantly analyzes the food, estimates portion sizes, and provides a highly accurate nutritional breakdown.

## Features

- **📸 AI Image Analysis**: Take a photo using your device's camera or upload an image to identify the exact food items.
- **📊 Precise Macros**: Get detailed breakdowns of Calories, Carbohydrates, Proteins, and Fats.
- **🔬 Micronutrient Details**: View deeper insights including Sodium, Potassium, Fiber, Sugar, Saturated Fats, and essential Vitamins.
- **⭐ Fitness Rating**: The AI evaluates your food on a scale of 1 to 10 based on its suitability for a healthy/fitness-oriented diet.
- **💡 Better Alternatives**: Receive automatically generated, healthier food alternatives broken down into **Vegetarian** and **Non-Vegetarian** categories.
- **📅 Daily Logging**: Save your entries directly into a local daily log to monitor your overall caloric intake and macro distribution against a daily target.
- **🎨 Premium UI**: A beautiful, modern, dark-themed interface built with Tailwind CSS, featuring glassmorphism effects and dynamic SVG progress rings.

## Tech Stack

- **Frontend**: HTML5, Vanilla JavaScript, Tailwind CSS
- **Backend**: Python, FastAPI
- **AI Engine**: Meta Llama-3.2-11b-Vision-Instruct hosted on Nvidia NIM

## Setup Instructions

### Prerequisites
- Python 3.10+
- An Nvidia API Key (from Nvidia NIM)

### Backend Setup
1. Open a terminal and navigate to the `backend` directory.
2. Install the required Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the `backend` directory and add your Nvidia API Key:
   ```env
   NVIDIA_API_KEY=your_api_key_here
   ```
4. Start the FastAPI server:
   ```bash
   python -m uvicorn main:app --host 0.0.0.0 --port 8000
   ```

### Frontend Setup
1. Open a new terminal in the `frontend` directory (or the project root).
2. Start a simple HTTP server:
   ```bash
   python -m http.server 5500
   ```
3. Open your browser and navigate to `http://localhost:5500` to start using the app!

## License
MIT License
