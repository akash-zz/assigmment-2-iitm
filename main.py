from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def get_data():
    return {"message": "Hello World"}


@app.get("/data")
def get_data():
    return {"id": 1, "name": "Akash", "role": "Software Engineer"}
