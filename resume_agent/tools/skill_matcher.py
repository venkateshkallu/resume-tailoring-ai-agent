def match_skills(
    candidate_skills: list[str],
    required_skills: list[str]
) -> dict[str, list[str] | int]:
    """Compare extracted candidate skills with job requirements."""

    candidate: set[str] = {
        skill.strip().lower()
        for skill in candidate_skills
    }

    required: set[str] = {
        skill.strip().lower()
        for skill in required_skills
    }

    matched: list[str] = sorted(candidate & required)
    missing: list[str] = sorted(required - candidate)

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "match_count": len(matched),
        "missing_count": len(missing)
    }