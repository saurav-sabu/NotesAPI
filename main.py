from fastapi import FastAPI
from src.auth.router import authRoute
from src.notes.router import notesRoute

app = FastAPI(
    title="NotesAPI",
    description='''
    NotesAPI is a RESTful note management application built with FastAPI that allows users to securely create, read, update, and delete personal notes. The application includes JWT-based authentication, user-specific note management, and asynchronous database operations using SQLAlchemy.
    ''',
    version="0.0.1"
)


@app.get("/health")
async def healthCheck():
    return {"message":"SUCCESS"}

app.include_router(authRoute,prefix="/v1",tags=["Auth"])
app.include_router(notesRoute,prefix="/v1",tags=["Notes"])