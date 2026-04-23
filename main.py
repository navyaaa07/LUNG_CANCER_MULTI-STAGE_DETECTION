from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from app.middleware.error_handler import error_handler_middleware
from app.api.routes import upload, validate, infer, report, history
from app.core.config import settings
import structlog

logger = structlog.get_logger()
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="Lung Scan",
    description="Pulmonary Analysis Platform",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.middleware("http")(error_handler_middleware)

# Register routes
for mod, prefix in [(upload, ""), (validate, ""), (infer, ""), (report, ""), (history, "")]:
    app.include_router(mod.router, prefix="/api")

@app.get("/api/health")
async def health():
    return {"status": "ok", "service": settings.APP_NAME}
