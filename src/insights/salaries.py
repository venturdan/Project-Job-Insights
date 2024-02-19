from typing import Union, List, Dict
from src.insights.jobs import ProcessJobs


class ProcessSalaries(ProcessJobs):
    def __init__(self):
        super().__init__()

    def get_max_salary(self) -> int:
        max_salary = float("-inf")
        for job in self.jobs_list:
            max_salary_str = job.get("max_salary", "")
            if max_salary_str and max_salary_str.replace(".", "").isdigit():
                max_salary = max(max_salary, float(max_salary_str))
        if max_salary == float("-inf"):
            return 0
        return int(max_salary)

    def get_min_salary(self) -> int:
        min_salary = float("inf")
        for job in self.jobs_list:
            min_salary_str = job.get("min_salary", "")
            if min_salary_str and min_salary_str.replace(".", "").isdigit():
                min_salary = min(min_salary, float(min_salary_str))
        if min_salary == float("inf"):
            return 0
        return int(min_salary)

    def matches_salary_range(self, job: Dict, salary: Union[int, str]) -> bool:
        if "min_salary" not in job or "max_salary" not in job:
            raise ValueError("min_salary ou max_salary estão ausentes")

        if not (
            str(job["min_salary"]).isdigit()
            and str(job["max_salary"]).isdigit()
        ):
            raise ValueError("min_salary ou max_salary estão ausentes")

        min_salary = float(job["min_salary"])
        max_salary = float(job["max_salary"])

        if min_salary > max_salary:
            raise ValueError("min_salary não pode ser maior que max_salary.")

        if not (
            isinstance(salary, int)
            or (isinstance(salary, str) and salary.isdigit())
        ):
            raise ValueError("min, max ou salary não é um valor válido.")
        salary = float(salary)
        return min_salary <= salary <= max_salary

    def filter_by_salary_range(
        self, jobs: List[dict], salary: Union[str, int]
    ) -> List[Dict]:
        filtered_jobs = []

        for job in jobs:
            try:
                if self.matches_salary_range(job, salary):
                    filtered_jobs.append(job)
            except ValueError:
                pass

        return filtered_jobs
