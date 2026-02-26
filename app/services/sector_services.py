import os
from dotenv import load_dotenv
from google import genai
load_dotenv()

# -----------------------------
# Static Sector Data (Mock DB)
# -----------------------------
SECTOR_DATA = {
    "technology": {
        "growth_rate": "6%",
        "market_size": "96 Billion USD",
        "risk_level": "High",
        "opportunities": [
            "AI software development",
            "Cloud computing services",
            "Cybersecurity solutions"
        ]
    },
    "healthcare": {
        "growth_rate": "5%",
        "market_size": "120 Billion USD",
        "risk_level": "Medium",
        "opportunities": [
            "Telemedicine",
            "Medical AI tools",
            "Biotech research"
        ]
    },
    "finance": {
        "growth_rate": "4%",
        "market_size": "150 Billion USD",
        "risk_level": "Medium",
        "opportunities": [
            "FinTech apps",
            "Digital payments",
            "AI-based credit scoring"
        ]
    }
}


# -----------------------------
# Initialize Gemini Client
# -----------------------------
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


# -----------------------------
# Generate AI Summary
# -----------------------------
def generate_ai_summary(sector: str, analysis_data: dict):
    """
    Mock AI summary (used for demo due to API quota limits).
    Gemini integration structure is preserved for production use.
    """

    return (
        f"The {sector.capitalize()} sector is currently experiencing a growth rate "
        f"of {analysis_data['growth_rate']} with an estimated market size of "
        f"{analysis_data['market_size']}. The sector carries a "
        f"{analysis_data['risk_level']} risk profile but presents strong "
        f"investment opportunities in areas such as "
        f"{', '.join(analysis_data['opportunities'])}. "
        f"Overall, this sector demonstrates promising long-term potential "
        f"for strategic investors."
    )

# -----------------------------
# Main Analysis Function
# -----------------------------
def analyze_sector_data(sector: str, user: str):
    sector = sector.lower()

    if sector not in SECTOR_DATA:
        return {
            "error": "Sector not found"
        }

    analysis = SECTOR_DATA[sector]

    # Generate AI summary
    ai_summary = generate_ai_summary(sector, analysis)

    # Create Markdown Report
    markdown_report = f"""
# {sector.upper()} Sector Market Analysis

**Growth Rate:** {analysis['growth_rate']}  
**Market Size:** {analysis['market_size']}  
**Risk Level:** {analysis['risk_level']}  

**Opportunities:**  
- {analysis['opportunities'][0]}
- {analysis['opportunities'][1]}
- {analysis['opportunities'][2]}

**AI Summary:**  
{ai_summary}
"""

    return {
        "sector": sector,
        "user": user,
        "analysis": analysis,
        "markdown_report": markdown_report
    }