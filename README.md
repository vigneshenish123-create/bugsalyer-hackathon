# AgriDoctor - AI Agricultural Monitoring System

## Overview
AgriDoctor is an AI-powered system for crop health monitoring using multispectral imagery and IoT sensor data.

## Project Structure
- `backend/`: FastAPI application (Python)
- `frontend/`: Next.js web dashboard (TypeScript/React)
- `ai_engine/`: Machine learning models and preprocessing scripts
- `data/`: Sample data and upload directory

## Setup Instructions

### 1. Backend Setup
Navigate to the `backend` folder and install dependencies:
```bash
cd backend
python -m venv venv
# Windows
.\venv\Scripts\activate
pip install -r requirements.txt
```
Start the server:
```bash
uvicorn main:app --reload
```
API Documentation: http://127.0.0.1:8000/docs

### 2. Frontend Setup
Navigate to the `frontend` folder and install dependencies:
```bash
cd frontend
npm install
```
Start the development server:
```bash
npm run dev
```
Open http://localhost:3000 to view the dashboard.

## Features
- **Dashboard**: View real-time field health, temperature, and alerts.
- **Upload**: API endpoint for multispectral image uploads.
- **AI**: Stubbed integration for crop health prediction.
