# 🩺 AI Prescription Parser Server

An AI-powered FastAPI application that extracts structured information from handwritten or printed medical prescriptions using Google's Gemini Multimodal API.

The application accepts a prescription image, sends it to the Gemini model for analysis, and returns structured JSON containing the doctor's name and prescribed medicines along with dosage, frequency, duration, and additional instructions.

---

# Features

- Upload prescription images (JPG, JPEG, PNG, etc.)
- AI-powered medicine extraction using Google Gemini
- Structured JSON response
- Automatic API documentation using Swagger UI
- FastAPI-based REST API
- Pydantic validation for reliable output

---

# Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Google Gemini API
- Pydantic

---

# Project Structure

```
.
├── main.py
├── requirements.txt
├── README.md
└── .env (optional)
```

---

# How It Works

1. User uploads a prescription image.
2. FastAPI validates that the uploaded file is an image.
3. The image is converted into a Gemini-compatible format.
4. Gemini analyzes the prescription.
5. The AI extracts:
   - Doctor Name
   - Medicine Name(s)
   - Dosage
   - Frequency
   - Duration
   - Instructions
6. The server returns the extracted information as structured JSON.

---

# Prerequisites

Before running the project, install:

- Python 3.10 or later
- Git (optional)

You also need a **Google Gemini API Key**.

Create one from:

https://aistudio.google.com/app/apikey

---

# Installation

## 1. Clone the repository

```bash
git clone https://github.com/yourusername/prescription-parser.git
```

```bash
cd prescription-parser
```

---

## 2. Create a Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If you don't have a requirements.txt yet, install manually:

```bash
pip install fastapi uvicorn google-genai python-multipart pydantic
```

---

## 4. Configure the Gemini API Key

### Windows (Command Prompt)

```cmd
set GEMINI_API_KEY=YOUR_API_KEY
```

### Windows (PowerShell)

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

### Linux/macOS

```bash
export GEMINI_API_KEY=YOUR_API_KEY
```

Replace

```
YOUR_API_KEY
```

with your actual Gemini API key.

---

# Running the Server

Run

```bash
python main.py
```

or

```bash
uvicorn main:app --reload
```

If successful, you will see something similar to:

```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

# Accessing the API

Once the server is running:

Home Page

```
http://127.0.0.1:8000/
```

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc Documentation

```
http://127.0.0.1:8000/redoc
```

---

# API Endpoints

## GET /

Returns server status.

### Response

```json
{
  "message": "Prescription Parser Server is running!"
}
```

---

## POST /scan-prescription

Uploads a prescription image and returns extracted medicine information.

### Request

- Method: POST
- Content-Type: multipart/form-data

Parameter

| Name | Type | Required |
|------|------|----------|
| file | Image | Yes |

---

### Sample Response

```json
{
  "doctor_name": "Dr. John Smith",
  "medicines": [
    {
      "name": "Paracetamol",
      "dosage": "500 mg",
      "frequency": "Twice daily",
      "duration": "5 days",
      "instructions": "After meals"
    },
    {
      "name": "Amoxicillin",
      "dosage": "250 mg",
      "frequency": "Three times daily",
      "duration": "7 days",
      "instructions": "Before food"
    }
  ]
}
```

---

# Testing the API

## Method 1: Swagger UI (Recommended)

Open

```
http://127.0.0.1:8000/docs
```

1. Click **POST /scan-prescription**
2. Click **Try it out**
3. Upload a prescription image
4. Click **Execute**
5. View the JSON response

---

## Method 2: cURL

```bash
curl -X POST \
"http://127.0.0.1:8000/scan-prescription" \
-F "file=@prescription.jpg"
```

---

## Method 3: Postman

1. Create a POST request.

URL

```
http://127.0.0.1:8000/scan-prescription
```

Body

```
form-data
```

Key

```
file
```

Type

```
File
```

Select a prescription image and click **Send**.

---

# Example Workflow

```
Prescription Image
          │
          ▼
 FastAPI Server
          │
          ▼
 Gemini Multimodal Model
          │
          ▼
 Structured JSON Output
          │
          ▼
 User/Application
```

---

# Error Handling

The API returns appropriate HTTP status codes.

| Status Code | Meaning |
|-------------|---------|
| 200 | Success |
| 400 | Uploaded file is not an image |
| 500 | Failed to process prescription |

---

# Requirements

Example `requirements.txt`

```
fastapi
uvicorn
google-genai
python-multipart
pydantic
```

---

# Future Improvements

- OCR preprocessing for improved handwriting recognition
- Support for PDF prescriptions
- Confidence scores for extracted medicines
- Drug interaction detection
- Medicine database validation
- Export results to CSV or PDF
- Patient information extraction
- Prescription history management

---

# Notes

- The application requires a valid **Gemini API Key**.
- Only image files are currently supported.
- Results depend on the quality and readability of the prescription image.
- Internet connectivity is required to communicate with the Gemini API.

---

# License

This project is intended for educational and research purposes. Ensure compliance with applicable healthcare data privacy regulations before using it in production.