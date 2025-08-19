# ❤️ Kubernetes MLOps for Heart Failure Risk Analysis


![Kubernetes](https://img.shields.io/badge/Kubernetes-blue?logo=kubernetes)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql)
![NGINX](https://img.shields.io/badge/NGINX-009900?logo=nginx)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker)
![SS](./images/1.png)

---

## 🚀 About Project

This project offers an end-to-end MLOps platform for **heart failure prediction**.
With modern data science and software development practices, it is designed to be both developer-friendly and work at real-world scale.

---

## 🧩 Services and Technologies in Architecture

| Service     | Description                                                                     | Technology   |
|-------------|--------------------------------------------------------------------------|-------------|
| **API**     | REST API that provides the machine learning model                              | FastAPI     |
| **UI**      | Web interface where users can enter data and receive predictions                  | Streamlit   |
| **DB**      | Persistent data storage (users, predictions, logs, etc.)                          | MySQL       |
| **Proxy**   |  Reverse proxy that manages all traffic and exposes services to the outside world            | NGINX       |
| **Orchestration** |Automatic management, scaling, and monitoring of all components      | Kubernetes  |
| **Development**   | For rapid development and local testing                          | Docker Compose |

---

## 🗂️ Project Structure
```bash
├── api
│   ├── app
│   │   ├── db.py
│   │   ├── main.py
│   │   ├── model
│   │   ├── models.py
│   │   └── train_model.py
│   ├── Dockerfile
│   └── requirements.txt
├── docker-compose.yaml
├── images
├── k8s
│   ├── api-deployment.yaml
│   ├── api-service.yaml
│   ├── db-deployment.yaml
│   ├── db-service.yaml
│   ├── ingress.yaml
│   ├── mysql-pv.yaml
│   ├── nginx-configmap.yaml
│   ├── nginx-deployment.yaml
│   ├── nginx-service.yaml
│   ├── ui-deployment.yaml
│   └── ui-service.yaml
├── nginx
│   ├── Dockerfile
│   └── nginx.conf
├── README.md
└── ui
    ├── app.py
    ├── Dockerfile
    └── requirements.txt


```
---

## ⚡ Quick Start

### 🐳 Local Development with Docker Compose

```bash
docker-compose up --build
```
- All services will start with a single command.
- Ideal for fast development and local testing.

---

### ☸️ Deployment on Kubernetes

1. Start Minikube:
```bash
minikube start
```
---
2. Apply all manifests:
```bash
kubectl apply -f k8s/
```
---
3. Enable Ingress and start the tunnel:
```bash
minikube addons enable ingress
minikube tunnel
```
---
4. Access the services:
To get your Minikube IP:
```bash
minikube ip
```
go to 'minikubeip'
![SS](./images/2.png)


--- 


## 🔗 Service Architecture
```bash
graph TD
    User[👤 User] -->|Web| NGINX
    NGINX -->|/api/| FastAPI
    NGINX -->|/| Streamlit
    FastAPI -->|SQL| MySQL
    Streamlit -->|REST| FastAPI
```

---


## 🛠️ Useful Commands

- List pods:
```bash
kubectl get pods
```
- List services:
```bash
kubectl get svc
```
- View pod logs:
```bash
kubectl logs <pod-name>
```
- Connect to a pod:
```bash
kubectl exec -it <pod-name> -- bash
```

---

## 📦 Dependencies
- Python 3.9+
- FastAPI
- Streamlit
- MySQL
- AutoGluon (or your ML library of choice)
- Kubernetes (Minikube recommended)
- Docker

--- 


## 🤝 Contribution
Pull requests and suggestions are welcome!
You can access the article I wrote about the step-by-step installation of the project at my Medium address: https://medium.com/@alcpayasli
---

## 📝 License
This project is licensed under the MIT license.