import json

def save_summary(data: list[dict], filepath: str) -> None:
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)