# HNG14 Stage 1 - Personal API (Python/FastAPI)

This project is a simple REST API built with Python and FastAPI as part of the HNG12 DevOps Stage 1 task. It is deployed on an AWS Ubuntu instance using Nginx as a reverse proxy and managed by a systemd service for persistence.

## 🚀 Features
- **FastAPI Framework:** High-performance Python backend.
- **Nginx Reverse Proxy:** Handles public traffic and forwards it to the local FastAPI port.
- **Systemd Management:** Ensures the API stays running 24/7.
- **SSL/TLS:** Secure communication via Let's Encrypt.

## 🔗 Live Deployment URL
[https://mariacelin.duckdns.org](https://mariacelin.duckdns.org)

## 🛠️ Endpoints

| Endpoint | Method | Description | Expected Response |
| :--- | :--- | :--- | :--- |
| `/` | GET | Root check | `{"message": "API is running"}` |
| `/health` | GET | Health status | `{"message": "healthy"}` |
| `/me` | GET | Personal info | `{"name": "...", "email": "...", "github": "..."}` |

## 💻 Local Setup Instructions

### 1. Clone the repository
```bash
git clone [https://github.com/Mclina/hng-stage1-api.git](https://github.com/Mclina/hng-stage1-api.git)
cd hng-stage1-api
2. Set up a virtual environment
Bash
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
Bash
pip install fastapi uvicorn
4. Run the application
Bash
uvicorn main:app --reload
The API will be available locally at http://127.0.0.1:8000.

⚙️ Deployment Details
Infrastructure: AWS EC2 (Ubuntu 24.04)

Web Server: Nginx (Reverse Proxy)

Process Manager: Systemd

Python Version: 3.12+
