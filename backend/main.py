
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from ast_analyzer import analyze_code
from ai_review import review_code

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "AI Code Review Agent Running"}

@app.post("/review")
async def review(file: UploadFile = File(...)):
    content = await file.read()
    code = content.decode("utf-8")

    ast_result = analyze_code(code)
    ai_result = review_code(code)

    return {
        "ast_analysis": ast_result,
        "ai_review": ai_result
    }
