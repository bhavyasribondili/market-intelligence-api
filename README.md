# Market Intelligence API

A FastAPI-based backend service that analyzes Indian market sectors and generates structured markdown trade opportunity reports.

---

##  Project Overview

Market Intelligence API is a secure backend service that:

- Accepts a sector name (like  technology, pharmaceuticals,health care)
- Collects relevant market data (in-memory for demo)
- Generates structured market analysis
- Produces a markdown trade opportunity report
- Applies authentication, session tracking, and rate limiting

This project demonstrates backend architecture, API security, AI integration structure, and clean code organization.

---

##  Features

- FastAPI backend (async-ready)
- Basic Authentication
- Per-user session tracking
- Rate limiting implementation
- Structured markdown report generation
- Clean separation of concerns
- Proper error handling
- OpenAPI (Swagger) documentation

---

## 🛠 Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- In-memory storage (no database)
- Google Gemini API structure (mocked for demo)

---

## 📂 Project Structure


project/
│
├── main.py # API entry point
├── services/
│ ├── data_service.py # Market data collection logic
│ ├── ai_service.py # AI analysis logic
│ ├── report_service.py # Markdown report generation
│
├── auth.py # Authentication logic
├── rate_limiter.py # Rate limiting logic
├── session_manager.py # Session tracking
├── requirements.txt
└── README.md


---

##  Security Features

- Basic Authentication
- Rate limiting per user
- Input validation
- Graceful error handling
- Proper HTTP status codes

---

## 📡 API Endpoint

### GET `/analyze/{sector}`

Generates a structured markdown market analysis report for the given sector.

### Example Request


GET /analyze/technology


### Example Response

```json
{
  "sector": "technology",
  "user": "bhavya",
  "analysis": {
    "growth_rate": "6%",
    "market_size": "96 Billion USD",
    "risk_level": "High",
    "opportunities": [
      "AI software development",
      "Cloud computing services",
      "Cybersecurity solutions"
    ]
  },
  "markdown_report": "# TECHNOLOGY Sector Market Analysis..."
}
⚙️ Installation & Setup
1️⃣ Clone the repository

git clone https://github.com/bhavyasribondili/market-intelligence-api.git
cd market-intelligence-api

2️⃣ Create virtual environment

python -m venv venv
venv\Scripts\activate  # Windows

3️⃣ Install dependencies

pip install -r requirements.txt

4️⃣ Run the server

uvicorn main:app --reload


Server will run at:


http://127.0.0.1:8000


Swagger documentation available at:


http://127.0.0.1:8000/docs 
## 🔑 How to Use the API

This API is protected using **Basic Authentication**.

You must provide valid credentials when making requests.

### Default Credentials (Demo)

Username: bhavya  
Password: password123  

---

## 📌 Option 1: Using Swagger UI (Recommended)

1. Open:
   http://127.0.0.1:8000/docs

2. Click **Authorize** (top right)

3. Enter:
   - Username: bhavya
   - Password: password123

4. Click **Authorize**

5. Expand:
   GET /analyze/{sector}

6. Enter a sector name like:
   technology

7. Click **Execute**

---

## 📌 Option 2: Using Curl

Example:


curl -X GET "http://127.0.0.1:8000/analyze/technology
"
-H "accept: application/json"
-H "Authorization: Basic YmhhdnlhOnBhc3N3b3JkMTIz"


---

## 📌 Option 3: Using Postman

1. Create new GET request:
   http://127.0.0.1:8000/analyze/technology

2. Go to Authorization tab
3. Select **Basic Auth**
4. Enter:
   - Username: bhavya
   - Password: password123

5. Send request

---

## 📌 Sample Valid Sectors

- technology
- healthcare
- finance

If an invalid sector is provided, the API returns:

404 Not Found



📊 Core Workflow

Accept sector name

Retrieve in-memory market data

Generate AI-based sector analysis (Gemini structure)

Create structured markdown report

Apply authentication and rate limiting

Return formatted JSON response

🧠 AI Integration

The architecture supports integration with Google Gemini API for real-time market analysis.
For demo purposes, AI responses are structured to simulate production behavior.

📝 Notes

In-memory storage used (as per assignment requirement)

No database required

Rate limiting prevents API abuse

Clean layered architecture maintained

 Author

Bhavya Sri Bondili
Backend Developer | Python | FastAPI


