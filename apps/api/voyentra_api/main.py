from fastapi import FastAPI

app = FastAPI(
    title="Voyentra API",
    description="AI-powered, supplier-neutral travel planning platform",
    version="0.1.0",
)


@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    return {"status": "ok"}
