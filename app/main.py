from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from app.services.sector_services import analyze_sector_data
import logging

app = FastAPI(
    title="Market Intelligence API",
    version="1.0.0"
)

# -----------------------------
# Logging Setup
# -----------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -----------------------------
# Basic Auth Setup
# -----------------------------
security = HTTPBasic()

# Dummy user (for demo)
VALID_USERNAME = "bhavya"
VALID_PASSWORD = "password123"


def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    if (
        credentials.username != VALID_USERNAME
        or credentials.password != VALID_PASSWORD
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    return credentials.username


# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/")
def root():
    return {"message": "Market Intelligence API is running 🚀"}


# -----------------------------
# Analyze Sector Endpoint
# -----------------------------
@app.get("/analyze/{sector}")
def analyze_sector(
    sector: str,
    username: str = Depends(authenticate)
):
    try:
        result = analyze_sector_data(sector, username)
        return result
    except Exception as e:
        logger.error(f"Error analyzing sector {sector}: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )