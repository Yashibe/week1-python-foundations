import json


def load_jobs(filepath: str) -> list[dict]:
    with open(filepath, 'r') as f:
        return json.load(f)


def filter_by_city(jobs: list[dict], city: str) -> list[dict]:
    return [job for job in jobs if (job.get("city") or "").strip().lower()  == city.strip().lower()]


def filter_by_min_salary(jobs: list[dict], min_salary: float) -> list[dict]:
    return [job for job in jobs if (job.get("salary_lpa") or 0) >= min_salary]

def save_jobs(jobs: list[dict], filepath: str) -> None :
    with open(filepath, 'w') as f: 
        json.dump(jobs, f, indent=2)



jobs = load_jobs("raw_jobs.json")

result = filter_by_city(jobs, "Pune")

hight_salary = filter_by_min_salary(result, 10.0)

print(len(jobs))
print(result)
print(len(result))
print(hight_salary)

save_jobs(result, "pune_jobs.json")
save_jobs(hight_salary, "high_paying_pune_jobs.json")