import requests
import socket

def register_to_consul():
    service_name = "borrow-service"
    service_port = 8003  # Port mà BorrowService đang chạy

    payload = {
        "Name": service_name,
        "ID": service_name,
        "Address": socket.gethostbyname(socket.gethostname()),
        "Port": service_port,
        "Check": {
            "HTTP": f"http://localhost:{service_port}/health",  # Health check URL
            "Interval": "5s",
            "Timeout": "3s"
        }
    }

    try:
        res = requests.put("http://localhost:8500/v1/agent/service/register", json=payload)
        print("✔ Registered service to Consul:", res.status_code)
    except Exception as e:
        print("❌ Failed to register service to Consul:", e)
