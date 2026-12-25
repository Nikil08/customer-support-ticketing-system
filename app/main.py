from fastapi import FastAPI

app = FastAPI(
    title="Customer Support Ticketing System",
    description="A REST API for managing customer support tickets.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Customer Support Ticketing System",
        "status": "Running"
    }