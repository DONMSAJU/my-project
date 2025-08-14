from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS setup for frontend-backend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or specify your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze_review(request: Request):
    data = await request.json()
    review = data.get("review")
    # Your analysis logic here
    return {"sentiment": "positive", "score": 0.9, "explanation": "Sample explanation"}

@app.post("/rephrase")
async def rephrase_review(request: Request):
    data = await request.json()
    review = data.get("review")
    # Your rephrasing logic here
    return {"rephrased": f"Rephrased: {review}"}