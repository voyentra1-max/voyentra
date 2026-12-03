import logging

from fastapi import FastAPI

from voyentra_api.core.config import get_settings

settings = get_settings()

logging.basicConfig(level=settings.log_level)

app = FastAPI(
    title="Voyentra API",
    description="AI-powered, supplier-neutral travel planning platform",
    version="0.1.0",
    debug=settings.debug,
)


@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    return {"status": "ok"}
