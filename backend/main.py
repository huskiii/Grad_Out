from fastapi import FastAPI
import uvicorn
import pickle
from contextlib import asynccontextmanager

from starlette.staticfiles import StaticFiles

from presentation.routes import api_router
from fastapi.middleware.cors import CORSMiddleware

from fastapi_pagination import add_pagination


# load vector data once on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    with open("testimonial.csv_vectors.pkl", "rb") as f:
        vector_data = pickle.load(f)
        app.extra["vector_data"] = vector_data

    print(f"loaded {len(vector_data['vectors'])} testimonial vectors.")

    with open("activity.csv_vectors.pkl", "rb") as activity_file:
        activity_vector_data = pickle.load(activity_file)
        app.extra["activity_vector_data"] = activity_vector_data

    print(f"loaded {len(activity_vector_data['vectors'])} activity vectors.")

    with open("course.csv_vectors.pkl", "rb") as course_file:
        course_vector_data = pickle.load(course_file)
        app.extra["course_vector_data"] = course_vector_data

    print(f"loaded {len(course_vector_data['vectors'])} course vectors.")

    yield


app = FastAPI(title="Gradout", lifespan=lifespan, version="0.1.0")
app.mount("/uploads", StaticFiles(directory="./uploads"), name="uploads")
app.mount("/photos", StaticFiles(directory="./photos"), name="photos")
app.include_router(api_router, prefix="/api")
# app.mount("/static", StaticFiles(directory="static"), name="static")

# Cross-Origin configuration
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT"],
    allow_headers=["Authorization", "Content-Type"],
)


add_pagination(app)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
