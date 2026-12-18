
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Login Page API",
    description="Backend service for the Login Page UI",
    version="1.0.0"
)

# Allow the React development server to communicate with FastAPI.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Login Page Backend is running"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "UP",
        "message": "Login Page API is working successfully"
    }
