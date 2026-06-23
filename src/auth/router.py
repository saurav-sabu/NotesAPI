from fastapi import APIRouter

authRoute =  APIRouter(prefix="/auth")

@authRoute.get("/")
async def register():
    return {"message":"Auth Route"}