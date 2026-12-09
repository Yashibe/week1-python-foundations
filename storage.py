import json
from models import RepoSummary

    
def save_summary(data: list[RepoSummary], filepath: str) -> None:
    plain_repos = [repo.model_dump() for repo in data]
    with open(filepath, 'w') as f:
        json.dump(plain_repos, f, indent=2)