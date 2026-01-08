from fastapi import APIRouter
from tools.nmap_tool import run_nmap

router = APIRouter()

@router.post("/scan/ip")
def ip_scan(target: str):
    output = run_nmap(target)
    return {
        "target": target,
        "output": output
    }
