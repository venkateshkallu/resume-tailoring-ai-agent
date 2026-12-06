def validate_resume(
    original_resume: str,
    generated_resume: str
) -> dict[str, str | int | bool]:
    """Check basic resume output integrity."""

    if not generated_resume.strip():
        return {"valid": False, "reason": "Empty output"}

    if len(generated_resume.strip()) < 100:
        return {"valid": False, "reason": "Output is too short"}

    if not generated_resume.startswith("#"):
        return {
            "valid": False,
            "reason": "Missing Markdown heading"
        }

    return {
        "valid": True,
        "message": "Basic structural validation passed",
        "source_length": len(original_resume),
        "output_length": len(generated_resume)
    }