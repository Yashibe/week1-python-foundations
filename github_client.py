import httpx
from pydantic import ValidationError
from models import RepoSummary

def fetch_repos(url: str) -> list[dict]:
    try:
        response = httpx.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        print("The request timed out.")
        return[]
    except httpx.HTTPStatusError as e:
        print(f"Server returned an error. {e.response.status_code}")
        return[]
    except httpx.RequestError as e:
        print(f"Network error occurred {e}")
        return[]

def extract_summary(repos: list[dict]) -> list[RepoSummary]:
    result = []
    for repo in repos:
        try:
            validated_repo = RepoSummary.model_validate(repo)
            result.append(validated_repo)
        except ValidationError as e:
            print(f"skipping invalid repo record: {e}")
    return result
