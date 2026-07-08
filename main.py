from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
from google.genai import types
import os

# Load environment variables
load_dotenv()

# Gemini Client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

app = FastAPI(title="KrishiMitra AI")

# Static Files
app.mount("/static", StaticFiles(directory="static"), name="static")


# =========================
# Home Page
# =========================
@app.get("/", include_in_schema=False)
async def home():
    return FileResponse("static/index.html")


# =========================
# Request Models
# =========================
class CropRequest(BaseModel):
    district: str
    soil_type: str
    water_availability: str


class ChatRequest(BaseModel):
    question: str


# =========================
# Health Check
# =========================
@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "app": "KrishiMitra AI"
    }


# =========================
# Crop Recommendation
# =========================
@app.post("/crop-recommendation")
async def crop_recommendation(data: CropRequest):

    prompt = f"""
You are an expert Indian agricultural advisor.

District: {data.district}
Soil Type: {data.soil_type}
Water Availability: {data.water_availability}

Provide:

1. Best crop recommendation
2. Why it is suitable
3. Expected profit potential
4. Water requirement
5. Risks
6. Farming tips

Keep response simple for Indian farmers.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "recommendation": response.text
    }


# =========================
# Farmer Chat
# =========================
@app.post("/chat")
async def chat(data: ChatRequest):

    prompt = f"""
You are KrishiMitra AI.

You help Indian farmers.

Answer clearly and practically.

Question:

{data.question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "answer": response.text
    }


# =========================
# Weather Advisory
# =========================
@app.get("/weather-alert")
async def weather_alert():

    prompt = """
Generate a sample agricultural weather advisory.

Include:

- Rain forecast
- Irrigation recommendation
- Fertilizer recommendation
- Pest warning

Keep it realistic and farmer-friendly.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "alert": response.text
    }


# =========================
# Crop Disease Detection
# =========================
@app.post("/disease-detection")
async def disease_detection(
    file: UploadFile = File(...)
):

    image_bytes = await file.read()

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[
            """
Analyze this crop image.

Provide:

1. Possible disease
2. Confidence level
3. Visible symptoms
4. Treatment
5. Prevention tips

Keep response concise.
            """,
            types.Part.from_bytes(
                data=image_bytes,
                mime_type=file.content_type
            )
        ]
    )

    return {
        "diagnosis": response.text
    }


# =========================
# Voice Endpoint (Future)
# =========================
@app.post("/voice-advisory")
async def voice_advisory():

    return {
        "message": "Voice advisory module coming soon"
    }


# =========================
# Expert Support Endpoint
# =========================
@app.get("/rsk-support")
async def rsk_support():

    return {
        "message": "Connected to Rythu Seva Kendra support system"
    }