from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return "I am running"


@app.get("/status")
def status():
    return {"response": "Ok"}
