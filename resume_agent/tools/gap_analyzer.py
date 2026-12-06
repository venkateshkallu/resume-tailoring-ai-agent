def analyse_gaps(
    matched_skills: list[str],
    missing_skills: list[str]
) -> dict[str, list[str] | float]:
    """Generate a structured job requirement gap report."""

    total = len(matched_skills) + len(missing_skills)

    match_percentage = (
        round(len(matched_skills) / total * 100, 2)
        if total else 0
    )

    return {
        "matched_requirements": matched_skills,
        "missing_requirements": missing_skills,
        "match_percentage": match_percentage
    }