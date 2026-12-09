import os
from dotenv import load_dotenv
from github_client import fetch_repos, extract_summary
from storage import save_summary


def main() -> None:
    load_dotenv()
    username = os.getenv("GITHUB_USERNAME", "octocat")
    output_file = os.getenv("OUTPUT_FILE", "api_output.json")

    url = f"https://api.github.com/users/{username}/repos"
    fetched_repos = fetch_repos(url)
    
    extracted_summary = extract_summary(fetched_repos)

    save_summary(extracted_summary, output_file)
    
    print(f"Fetched and saved {len(extracted_summary)} repos for '{username}' to {output_file}.")

if __name__ == "__main__":
    main()