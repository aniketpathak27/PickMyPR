import requests
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from core import get_issue, get_verdict, search_issues

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://localhost:5173"],
    allow_methods=["GET"],
)

def error(status,message):
    return JSONResponse(status_code=status, content={"detail": message})

@app.exception_handler(requests.exceptions.HTTPError)
def github_error(request: Request, exc: requests.exceptions.HTTPError):
    code = exc.response.status_code
    if code == 404:
        return error(404, "Issue not found")
    if code in (403, 429):
        return error(429, "GitHub limit reached. Try again later.")
    return error(502, "GitHub returned an error")

@app.exception_handler(ValueError)
def bad_input(request: Request, exc: ValueError):
    return error(400, str(exc))

@app.exception_handler(requests.exceptions.RequestException)
def network_error(request: Request, exc: requests.exceptions.RequestException):
    return error(503, "Could not reach GitHub")

@app.get("/check")
def check(link: str):
    return get_verdict(get_issue(link))

@app.get("/search")
def search(language: str, keyword: str = ""):
    return [
        {
            "title": i["title"],
            "link": i["html_url"],
            "updated": i["updated_at"],
            "comments": i["comments"],
        }
        for i in search_issues(language, keyword)
    ]