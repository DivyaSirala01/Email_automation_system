from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "AI Email Automation System Running"}