import httpx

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
    except httpx.ReadError as e:
        print(f"Network error occured {e}")
        return[]

def extract_summary(repos: list[dict]) -> list[dict]:
    result=[]
    for repo in repos:
        result.append({

            "name": repo.get("name"),
            "language": repo.get("language"),
            "stars": repo.get("stargazers_count"),
            "url": repo.get("html_url")
        })
    return result

