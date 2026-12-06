from pathlib import Path
import re


def check_feature(repo_path, feature_name, keywords):
    root = Path(repo_path)

    source_files = list((root / "src/click").rglob("*.py"))
    test_files = list((root / "tests").rglob("test_*.py"))

    matches = []
    exact_phrase_matches = []

    phrases = [
        feature_name.lower(),
        feature_name.lower().replace(" ", "_")
    ]

    for file in source_files + test_files:
        content = file.read_text(
            encoding="utf-8",
            errors="ignore"
        ).lower()

        found = [
            word for word in keywords
            if re.search(
                r"\b" + re.escape(word.lower()) + r"\b",
                content
            )
        ]

        if found:
            matches.append({
                "file": str(file.relative_to(root)),
                "matched_keywords": found,
                "match_count": len(found)
            })

        for phrase in phrases:
            if phrase in content:
                exact_phrase_matches.append(
                    str(file.relative_to(root))
                )
                break

    if exact_phrase_matches:
        status = "possible_duplicate"
    else:
        status = "needs_manual_review"

    return {
        "feature": feature_name,
        "status": status,
        "exact_phrase_matches": exact_phrase_matches,
        "keyword_evidence": matches,
        "review_required": True
    }