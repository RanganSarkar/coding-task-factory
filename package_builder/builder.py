import json
import shutil
from pathlib import Path


def build_package(source_dir, output_dir):
    source = Path(source_dir)
    output = Path(output_dir)

    required = [
        "instruction.md",
        "task.toml",
        "environment/Dockerfile",
        "solution/solve.sh",
        "tests/Dockerfile",
        "tests/test.sh",
        "tests/test_outputs.py",
    ]

    missing = [item for item in required if not (source / item).is_file()]

    if missing:
        raise FileNotFoundError(
            f"Incomplete task package {source.name}: {missing}"
        )

    if output.exists():
        shutil.rmtree(output)

    shutil.copytree(
        source,
        output,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git")
    )

    return {
        "name": source.name,
        "source": str(source),
        "output": str(output),
        "files": [
            str(p.relative_to(output))
            for p in output.rglob("*")
            if p.is_file()
        ],
        "status": "packaged"
    }


def build_all_packages(task_names, source_root="harbor_tasks",
                       output_root="generated_tasks"):
    results = []

    for name in task_names:
        result = build_package(
            Path(source_root) / name,
            Path(output_root) / name
        )
        results.append(result)
        print(f"Packaged: {name}")

    return results
