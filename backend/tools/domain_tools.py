import socket
import requests

def scan_domain(domain):
    try:
        ip = socket.gethostbyname(domain)

        response = requests.get(
            "https://" + domain,
            timeout=5,
            allow_redirects=True
        )

        return {
            "domain": domain,
            "ip": ip,
            "status_code": response.status_code,
            "headers": dict(response.headers)
        }

    except Exception as e:
        return {"error": str(e)}
