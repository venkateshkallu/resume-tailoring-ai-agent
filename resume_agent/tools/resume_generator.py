from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR = BASE_DIR / "output"

def generate_resume(markdown_content: str) -> dict[str, str]:
    """Save the tailored resume as a Markdown file."""

    if not markdown_content.strip():
        return {"error": "Resume content is empty"}

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "tailored_resume.md"
    output_file.write_text(
        markdown_content,
        encoding="utf-8"
    )

    return {
        "status": "success",
        "filename": output_file.name,
        "location": str(output_file)
    }