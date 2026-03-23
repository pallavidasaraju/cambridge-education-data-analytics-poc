"""
Higher Education Data Analytics Platform — Synthetic Data Generator
Generates UCAS/HESA-aligned university admissions, attainment, and student services datasets.
"""
from __future__ import annotations
import random
from datetime import datetime, timedelta
from typing import Any

SUBJECTS = ["Computer Science", "Medicine", "Law", "Engineering", "Social Sciences", "Natural Sciences", "Economics"]
ENTRY_ROUTES = ["A-Level", "Access Course", "Apprenticeship", "International", "Mature", "Clearing"]
WIDENING_PARTICIPATION = [True, False, False, False]
DEGREE_OUTCOMES = ["First", "2:1", "2:2", "Third", "Pass", "Fail", "Withdrawn"]
SERVICE_TYPES = ["Academic Support", "Mental Health", "Disability Support", "Careers", "Financial Aid"]
FOI_CATEGORIES = ["Admissions Data", "Staff Data", "Complaints", "Financial Information", "Research Data"]
HESA_CODES = {"CS": "Computer Science", "ME": "Medicine", "LW": "Law", "EN": "Engineering", "SS": "Social Sciences"}


def random_year(start: int = 2019, end: int = 2024) -> int:
    return random.randint(start, end)


def generate_ucas_applications(n: int = 300) -> list[dict[str, Any]]:
    records = []
    for i in range(n):
        entry_year = random_year()
        accepted = random.random() > 0.35
        records.append({
            "applicant_id": f"UCAS-{i+1:06d}",
            "entry_year": entry_year,
            "subject": random.choice(SUBJECTS),
            "hesa_code": random.choice(list(HESA_CODES.keys())),
            "entry_route": random.choice(ENTRY_ROUTES),
            "widening_participation": random.choice(WIDENING_PARTICIPATION),
            "accepted": accepted,
            "enrolled": accepted and random.random() > 0.15,
            "school_type": random.choice(["State", "Independent", "Grammar", "International"]),
            "region": random.choice(["East", "London", "North West", "South East", "Midlands", "International"]),
        })
    return records


def generate_hesa_attainment(n: int = 250) -> list[dict[str, Any]]:
    records = []
    for i in range(n):
        graduation_year = random_year(2020, 2024)
        records.append({
            "student_id": f"HESA-{i+1:06d}",
            "graduation_year": graduation_year,
            "subject": random.choice(SUBJECTS),
            "hesa_code": random.choice(list(HESA_CODES.keys())),
            "degree_outcome": random.choice(DEGREE_OUTCOMES),
            "widening_participation": random.choice(WIDENING_PARTICIPATION),
            "entry_route": random.choice(ENTRY_ROUTES),
            "employment_6m": random.random() > 0.25,
            "further_study_6m": random.random() > 0.6,
        })
    return records


def generate_service_uptake(n: int = 150) -> list[dict[str, Any]]:
    records = []
    for i in range(n):
        records.append({
            "record_id": f"SVC-{i+1:05d}",
            "service_type": random.choice(SERVICE_TYPES),
            "academic_year": f"{random_year(2020, 2023)}/{random_year(2021, 2024)}",
            "sessions_used": random.randint(1, 20),
            "outcome_positive": random.random() > 0.3,
            "gdpr_compliant": True,
            "foi_category": random.choice(FOI_CATEGORIES),
        })
    return records


def generate_admissions_summary(apps: list[dict]) -> dict[str, Any]:
    total = len(apps)
    accepted = sum(1 for a in apps if a["accepted"])
    wp = sum(1 for a in apps if a["widening_participation"])
    return {
        "total_applications": total,
        "acceptance_rate_pct": round(accepted / total * 100, 1),
        "widening_participation_pct": round(wp / total * 100, 1),
        "by_subject": {s: sum(1 for a in apps if a["subject"] == s) for s in SUBJECTS},
    }


if __name__ == "__main__":
    apps = generate_ucas_applications(300)
    attainment = generate_hesa_attainment(250)
    services = generate_service_uptake(150)
    summary = generate_admissions_summary(apps)
    print(f"UCAS apps: {summary['total_applications']}, acceptance: {summary['acceptance_rate_pct']}%")
    print(f"HESA attainment: {len(attainment)}, Services: {len(services)}")
