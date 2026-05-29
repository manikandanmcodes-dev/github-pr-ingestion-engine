from fastapi import FastAPI

from backend.github.extract_pr_data import extract_pull_requests

app = FastAPI()


@app.get("/")
def home():
    return {"message": "ReviewFlow AI running"}


@app.get("/pull-requests")
def get_pull_requests():

    data = extract_pull_requests(
        "manikandanmcodes-dev/reviewflow-ai"
    )

    return data