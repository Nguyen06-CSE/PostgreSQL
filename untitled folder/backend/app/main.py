from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="FastAPI + PostgreSQL Backend",
    description="API cho ứng dụng của bạn với FastAPI, Swagger UI và PostgreSQL",
    version="1.0.0",
)

from app.api.v1.endpoints import departments

app.include_router(departments.router, prefix="/api/v1/endpoints")

from app.api.v1.endpoints import roles

app.include_router(roles.router, prefix="/api/v1/endpoints")


from app.api.v1.endpoints import courses

app.include_router(courses.router, prefix="/api/v1/endpoints")


# Cấu hình CORS để cho phép Frontend (React + Vite) truy cập API
origins = [
    "http://localhost:5173",  # Cổng mặc định của Vite
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", tags=["Root"])
def read_root():
    return {"message": "Chào mừng đến với FastAPI Backend API!"}

@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
        "database": "connected (mocked)"
    }
