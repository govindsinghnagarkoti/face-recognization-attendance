from fastapi import FastAPI
from fastapi.responses import JSONResponse
import time
from app.api.user_routes import router as user_router
app = FastAPI()

# Health check endpoint
@app.get("/health", tags=["Health"])
def health_check():
    return JSONResponse(content={"status": "ok", "message": "Service is healthy", "timestamp": time.time(),}, status_code=200)


app.include_router(user_router, prefix="/api", tags=["Users"])