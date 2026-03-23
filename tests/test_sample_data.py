"""Tests for Higher Education Data Analytics Platform."""
import pytest
from sample_data import generate_ucas_applications, generate_hesa_attainment, generate_service_uptake, generate_admissions_summary


def test_ucas_count():
    apps = generate_ucas_applications(80)
    assert len(apps) == 80


def test_ucas_fields():
    apps = generate_ucas_applications(10)
    required = ["applicant_id", "entry_year", "subject", "hesa_code", "entry_route",
                "widening_participation", "accepted", "enrolled", "school_type", "region"]
    for a in apps:
        for field in required:
            assert field in a, f"Missing: {field}"


def test_enrolled_subset_of_accepted():
    apps = generate_ucas_applications(100)
    for a in apps:
        if a["enrolled"]:
            assert a["accepted"] is True


def test_hesa_attainment_count():
    att = generate_hesa_attainment(70)
    assert len(att) == 70


def test_hesa_fields():
    att = generate_hesa_attainment(10)
    required = ["student_id", "graduation_year", "subject", "degree_outcome",
                "widening_participation", "entry_route", "employment_6m", "further_study_6m"]
    for a in att:
        for field in required:
            assert field in a, f"Missing: {field}"


def test_degree_outcomes_valid():
    valid = {"First", "2:1", "2:2", "Third", "Pass", "Fail", "Withdrawn"}
    att = generate_hesa_attainment(50)
    for a in att:
        assert a["degree_outcome"] in valid


def test_service_uptake_count():
    svc = generate_service_uptake(60)
    assert len(svc) == 60


def test_service_fields():
    svc = generate_service_uptake(10)
    required = ["record_id", "service_type", "academic_year", "sessions_used",
                "outcome_positive", "gdpr_compliant", "foi_category"]
    for s in svc:
        for field in required:
            assert field in s, f"Missing: {field}"


def test_gdpr_compliant():
    svc = generate_service_uptake(50)
    for s in svc:
        assert s["gdpr_compliant"] is True


def test_sessions_positive():
    svc = generate_service_uptake(50)
    for s in svc:
        assert s["sessions_used"] >= 1


def test_admissions_summary_fields():
    apps = generate_ucas_applications(100)
    summary = generate_admissions_summary(apps)
    assert "total_applications" in summary
    assert "acceptance_rate_pct" in summary
    assert "widening_participation_pct" in summary
    assert "by_subject" in summary


def test_admissions_summary_totals():
    apps = generate_ucas_applications(100)
    summary = generate_admissions_summary(apps)
    assert summary["total_applications"] == 100
    assert 0 <= summary["acceptance_rate_pct"] <= 100
