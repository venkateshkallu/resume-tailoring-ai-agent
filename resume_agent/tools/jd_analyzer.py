def analyse_job_description(jd_text: str) -> dict[str, str]:
    """Prepare job requirements for comparison."""

    if not jd_text.strip():
        return {"error": "Job description is empty"}

    return {
        "job_requirements": jd_text,
        "analysis_status": "ready_for_candidate_matching"
    }