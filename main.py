from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from tools.fetch_epic import fetch_epic_data
from tools.generate_strategy import generate_strategy
import uvicorn
import os

app = FastAPI(title="EpicStrat AI")

# Enable CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class EpicRequest(BaseModel):
    epic_id: str

class StrategyRequest(BaseModel):
    epic_data: dict
    template: str
    custom_template_base64: str = None

@app.post("/api/fetch")
async def fetch_epic(request: EpicRequest):
    data = fetch_epic_data(request.epic_id)
    if "error" in data:
        raise HTTPException(status_code=404, detail=data["error"])
    return data

@app.post("/api/generate")
async def generate(request: StrategyRequest):
    result = generate_strategy(request.epic_data, request.template, request.custom_template_base64)
    if "error" in result:
        raise HTTPException(status_code=500, detail=result["error"])
    return result

# Serve Static Files (Frontend)
app.mount("/", StaticFiles(directory=".", html=True), name="static")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
