from feature_analyser.candidates import CANDIDATES
from feature_analyser.analyser import check_feature


def generate_tasks(repo_path="click"):
    generated_tasks = []

    for candidate in CANDIDATES:
        analysis = check_feature(
            repo_path,
            candidate["name"],
            candidate["keywords"]
        )

        task = {
            "id": candidate["id"],
            "name": candidate["name"],
            "description": candidate["description"],
            "keywords": candidate["keywords"],
            "novelty_analysis": analysis,
            "status": analysis["status"]
        }

        generated_tasks.append(task)

    return generated_tasks