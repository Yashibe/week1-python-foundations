import json


def load_jobs(filepath: str) -> list[dict]:
    with open(filepath, 'r') as f:
        return json.load(f)


def filter_by_city(jobs: list[dict], city: str) -> list[dict]:
    return [job for job in jobs if (job.get("city") or "").strip().lower()  == city.strip().lower()]


def save_jobs(jobs: list[dict], filepath: str) -> None :
    with open(filepath, 'w') as f: 
        json.dump(jobs, f, indent=2)



jobs = load_jobs("raw_jobs.json")

result = filter_by_city(jobs, "Pune")

print(len(jobs))
print(result)
print(len(result))

save_jobs(result, "pune_jobs.json")