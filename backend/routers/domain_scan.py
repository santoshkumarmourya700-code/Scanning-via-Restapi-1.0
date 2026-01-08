from fastapi import APIRouter
from tools.domain_tools import scan_domain

router = APIRouter()

@router.post("/scan/domain")
def domain_scan(domain: str):
    return scan_domain(domain)
