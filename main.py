from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to the FastAPI application!"}

@app.get("/about")
def about():
    dict = {
        "name": "FastAPI Application",
        "version": "1.0.0",
        "description": "This is a sample FastAPI application."
    }
    return dict