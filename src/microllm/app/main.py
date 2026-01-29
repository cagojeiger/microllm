"""MicroLLM Gateway - Main FastAPI Application"""

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(
    title="MicroLLM Gateway",
    description="Lightweight LLM Gateway with Budget Enforcement",
    version="0.1.0",
)


@app.get("/health")
async def health() -> JSONResponse:
    """Health check endpoint"""
    return JSONResponse(
        content={
            "status": "ok",
            "service": "microllm-gateway",
            "version": "0.1.0",
        }
    )


@app.get("/")
async def root() -> JSONResponse:
    """Root endpoint"""
    return JSONResponse(
        content={
            "message": "MicroLLM Gateway",
            "version": "0.1.0",
            "docs": "/docs",
        }
    )
