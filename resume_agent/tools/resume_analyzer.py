def analyse_resume(resume_text: str) -> dict[str, str]:
    """Prepare candidate information for resume tailoring."""

    if not resume_text.strip():
        return {"error": "Resume content is empty"}

    return {
        "candidate_information": resume_text,
        "analysis_status": "ready_for_job_matching"
    }