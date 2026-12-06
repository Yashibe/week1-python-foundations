import json
import httpx

def fetch_repos(url: str) -> list[dict]:
    try:
        response = httpx.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except httpx.TimeoutException:
        print("The request timed out.")
        return []
    except httpx.HTTPStatusError as e:
        print(f"Server returned an error {e.response.status_code}") 
        return []
    except httpx.RequestError as e:
        print(f"Network error occurred: {e}")
        return []

def extract_summary(repos: list[dict]) -> list[dict]:
    result = []
    for repo in repos:
        result.append({
            "name": repo.get("name"),
            "language": repo.get("language"),
            "stars": repo.get("stargazers_count"),
            "url": repo.get("html_url")
        })
    return result

def save_summary(data: list[dict], filepath: str) -> None:
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

fetched_repos = fetch_repos("https://api.github.com/users/octocat/repos")

extracted_summary = extract_summary(fetched_repos)


print(f"Fetched and Saved {len(extracted_summary)} repos.")

save_summary(extracted_summary, "api_output.json")