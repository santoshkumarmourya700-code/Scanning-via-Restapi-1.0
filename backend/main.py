from fastapi import FastAPI
from database import Base, engine
from routers import auth_routes, ip_scan, domain_scan, reports
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Pentest Dashboard")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router)
app.include_router(ip_scan.router)
app.include_router(domain_scan.router)
app.include_router(reports.router)

@app.get("/")
def root():
    return {"status": "Malik chal Rha hu 200 OK BOSS"}
