from fastapi import APIRouter

notesRoute = APIRouter(prefix="/notes")

@notesRoute.get("/")
async def get_notes():
    return {"message":"Got the notes successfully"}