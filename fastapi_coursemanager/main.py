from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI Course Management API Running"}

@app.get("/courses")
def get_courses():
    return [
        {
            "id": 1,
            "name": "Python Programming",
            "code": "CS101"
        },
        {
            "id": 2,
            "name": "Machine Learning",
            "code": "AI101"
        }
    ]