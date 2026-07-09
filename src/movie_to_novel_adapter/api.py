from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from movie_to_novel_adapter.crew import MovieToNovelAdapterCrew

app = FastAPI(
    title="Movie to Novel Adapter API",
    version="1.0.0"
)


class MovieRequest(BaseModel):
    movie_name: str


class MovieResponse(BaseModel):
    result: str


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/generate")
async def generate(request: MovieRequest):
    crew = MovieToNovelAdapterCrew().crew()

    result = await crew.kickoff_async(
        inputs={
            "movie_name": request.movie_name
        }
    )

    return {
        "result": str(result)
    }