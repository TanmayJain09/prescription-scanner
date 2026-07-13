import os
import json
from fastapi import FastAPI, File, UploadFile, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from google import genai
from google.genai import types

app = FastAPI(title="AI Prescription Parser Server")

# Initialize the Gemini Client (It automatically looks for the GEMINI_API_KEY environment variable)
try:
    client = genai.Client()
except Exception as e:
    print(f"Error initializing Gemini Client. Make sure GEMINI_API_KEY is set: {e}")

# Define the structured data template we want the AI to return
class Medicine(BaseModel):
    name: str
    dosage: Optional[str] = "Not specified"
    frequency: Optional[str] = "Not specified"
    duration: Optional[str] = "Not specified"
    instructions: Optional[str] = "None"

class PrescriptionData(BaseModel):
    doctor_name: Optional[str] = "Unknown"
    medicines: List[Medicine]

@app.get("/")
def home():
    return {"message": "Prescription Parser Server is running!"}

@app.post("/scan-prescription", response_model=PrescriptionData)
async def scan_prescription(file: UploadFile = File(...)):
    # 1. Validate file type
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Uploaded file must be an image.")
    
    try:
        # 2. Read image bytes
        image_bytes = await file.read()
        
        # 3. Create a Part object for the multimodal input
        image_data = types.Part.from_bytes(
            data=image_bytes,
            mime_type=file.content_type,
        )
        
        # 4. Prompt the model with Structured Outputs enabled
        prompt = (
            "Analyze this doctor's prescription image. Extract the doctor's name "
            "and all listed medicines along with their dosage, frequency, duration, "
            "and specific instructions. Be precise, especially with handwriting."
        )
        
        response = client.models.generate_content(
            model='gemini-3.5-flash',
            contents=[image_data, "exract the exact medicinesnames from prescription..."],
            config=types.GenerateContentConfig(
                # This forces the model to return data fitting our exact schema
                response_mime_type="application/json",
                response_schema=PrescriptionData,
            ),
        )
        
        # 5. Parse the string JSON returned by the AI into a Python dictionary
        parsed_data = json.loads(response.text)
        return parsed_data

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process prescription: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)