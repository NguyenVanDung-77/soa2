import requests
import socket

def register_to_consul():
    service_name = "user-service"
    service_port = 8001  # Django runserver port

    payload = {
        "Name": service_name,
        "ID": service_name,
        "Address": socket.gethostbyname(socket.gethostname()),
        "Port": service_port,
        "Check": {
            "HTTP": f"http://localhost:{service_port}/api/users/list/",
            "Interval": "5s",
            "Timeout": "3s"
        }
    }

    try:
        res = requests.put("http://localhost:8500/v1/agent/service/register", json=payload)
        print("✔ Registered service to Consul:", res.status_code)
    except Exception as e:
        print("❌ Failed to register service to Consul:", e)
