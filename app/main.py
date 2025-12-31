import ollama
import asyncio
import httpx
import uvicorn
from fastapi import FastAPI, HTTPException, UploadFile, File
from pydantic import BaseModel
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
# from ollama_client import stream_generate
from redis.asyncio import Redis  # redis-py의 async 클라이언트
import json
from routers import temp_router
from routers import user_router

from rag.chroma_db import ChromaRAG
from fastapi import UploadFile, File

# from fastapi.middleware.cors import CORSMiddleware
# from transformers import pipeline
# 스트리밍 엔드포인트 (실시간 토큰 반환, 더 빠른 체감)
from fastapi.responses import StreamingResponse
from schemas import *



app = FastAPI()

# 여기에서 각각의 router를 등록
app.include_router(temp_router.router)
app.include_router(user_router.router)

# Redis 설정 (로컬 개발 기준, 프로덕션에서는 환경변수로 관리)
REDIS_URL = "redis://localhost:6379"
# 앱 상태에 Redis 클라이언트 저장
app.state.redis = None  # 아직 연결안됨. fastapi시작할 때 redis도 연결해두려고 함.

# Static 파일 설정 (CSS, JS, 이미지 등)
app.mount("/static", StaticFiles(directory="static"), name="static")
# Templates 설정
templates = Jinja2Templates(directory="templates")

# CORS 설정 (클라이언트 도메인 허용, 개발 시 "*"로 테스트)
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # 프로덕션에서는 특정 도메인으로 제한, 예: ["http://localhost:3000"]
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# 사용할 모델 이름 (미리 ollama pull <model>로 다운로드 필요, 예: ollama pull llama3.2)
# MODEL = "llama3.2:3b"
# MODEL = "gemma3:4b"
MODEL = "gemma3:1b"
OLLAMA_BASE_URL = "http://localhost:11434"

@app.get("/")
def read_root(request: Request):
    return templates.TemplateResponse("index.html", context={"request": request})

@app.get("/ollama-test")
def ollamatest(request: Request):
    return templates.TemplateResponse("ollama-test.html", context={"request": request})



##################################
# 크로마db test
##################################


from fastapi import HTTPException
from schemas import *
# from chroma_db import ChromaRAG
from fastapi import UploadFile, File

