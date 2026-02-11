from fastapi import FastAPI
from routers import user
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], # 리액트 주소 허용
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.incloude_router(user.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the API"}