# backend/app/main.py
import logging
import os
from typing import Optional


from fastapi import FastAPI, Request, Response, HTTPException
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware


from .config import load_config
from .pricing_loader import PricingLoader
from .version_router import VersionRouter




# ---- init ----
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("pricing-app")


config = load_config(os.environ.get("CONFIG_PATH"))
loader = PricingLoader(data_dir=os.path.join(os.path.dirname(__file__), "..", "data"))
router = VersionRouter(config)


app = FastAPI(title="Blue-Green Pricing API")


# Allow the Vite dev server origin so cookies and fetch credentials work smoothly in dev.
origins = ["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3000"]
app.add_middleware(
CORSMiddleware,
allow_origins=origins,
allow_credentials=True,
allow_methods=["GET", "POST", "OPTIONS"],
allow_headers=["*"],
)




def _get_client_ip(request: Request) -> str:
    forwarded = request.headers.get("x-forwarded-for")
    if forwarded:
# may be a comma-separated list
        return forwarded.split(",")[0].strip()
# fallback
    client = request.client
    return client.host if client else "127.0.0.1"




@app.get("/pricing")
async def get_pricing(request: Request):
    client_ip = _get_client_ip(request)
    version, method = router.select(request, client_ip)
    data = loader.get(version)
    if data is None:
# fallback to 'blue' if something wrong
        data = loader.get("blue") or {"error": "no pricing available"}
response = JSONResponse(content=data)


# ensure sticky cookie if enabled and cookie not already present
cookie_cfg = config.get("cookie", {})
cookie_name = cookie_cfg.get("name", "pricing_version")