from fastapi import FastAPI

app = FastAPI(title="Py/Terraform/Ansible Starter", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def root():
    return {"message": "Hello from FastAPI on EC2 via Terraform + Ansible!"}
