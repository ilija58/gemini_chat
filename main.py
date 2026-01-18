from contextlib import asynccontextmanager

from fastapi import FastAPI, Body, Request
from fastapi.middleware.cors import CORSMiddleware

import gemini_client
from db import engine, Base, get_user_requests, add_request_data


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    print("Все таблицы созданы")
    yield
app = FastAPI(title="Pet-проект",lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/requests")
def get_requests(request: Request):
    user_ip_address = request.client.host
    print(f"IP: {user_ip_address}")
    user_requests = get_user_requests(ip_address=user_ip_address)
    return user_requests

@app.post("/requests")
def send_prompt(request: Request, prompt: str = Body(embed=True)):
    user_ip_address = request.client.host
    answer = gemini_client.get_answer_from_gemini(prompt)
    add_request_data(ip_address=user_ip_address, prompt=prompt, response=answer)
    return {"response": answer}