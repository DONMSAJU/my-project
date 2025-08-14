from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from transformers import pipeline

# Initialize FastAPI app
app = FastAPI()

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load models with error handling
try:
    sentiment_classifier = pipeline("sentiment-analysis", model="cardiffnlp/twitter-roberta-base-sentiment-latest")
    generator = pipeline("text2text-generation", model="t5-small")
    print("Models loaded successfully.")
except Exception as e:
    print(f"Error loading models: {e}")

@app.post("/analyze")
async def analyze_review(request: Request):
    data = await request.json()
    review = data.get("review")
    
    if not review or not review.strip():
        return {"error": "Please provide a review."}
    
    # Debug: Print input
    print(f"Analyzing review: {review}")
    
    # Sentiment analysis
    try:
        sentiment_result = sentiment_classifier(review)[0]
        sentiment = sentiment_result['label'].upper()  # POSITIVE, NEUTRAL, NEGATIVE
        score = round(sentiment_result['score'], 2)
    except Exception as e:
        print(f"Sentiment analysis failed: {e}")
        return {"error": "Sentiment analysis failed. Check server logs."}
    
    # Generate explanation if negative
    explanation = "Not applicable (review is not negative)."
    if sentiment == "NEGATIVE":
        try:
            prompt = f"Explain briefly why this product review is negative: {review}"
            explanation = generator(prompt, max_length=100)[0]['generated_text']
        except Exception as e:
            print(f"Explanation generation failed: {e}")
            explanation = "Error generating explanation."
    
    # Generate rephrased version
    try:
        prompt = f"Rephrase this review in a neutral, brand-friendly tone: {review}"
        rephrased = generator(prompt, max_length=100)[0]['generated_text']
    except Exception as e:
        print(f"Rephrasing failed: {e}")
        rephrased = "Error generating rephrased version."
    
    # Return results
    return {
        "sentiment": sentiment.lower(),
        "score": score,
        "explanation": explanation,
        "rephrased": rephrased
    }