import json
import shutil
import tomllib
from pathlib import Path

from repository_analyser.scanner import analyse_repository
from package_builder.builder import build_all_packages


ROOT = Path(__file__).parent
REPOSITORY = ROOT / "click-baseline"

TASK_NAMES = [
    "click-command-order",
    "cli-runner-context-settings",
    "parameter-spec",
    "control-character-echo",
    "help-word-wrapping",
]

EXPECTED_COMMIT = "cf19179e8e2fd54c601378cec9e0d21bb12b6fb1"


def main():
    print("=" * 55)
    print("          CLICK TASK FACTORY")
    print("=" * 55)

    # 1. Analyse the supplied repository.
    print("\n[1/4] Analysing repository...")
    analysis = analyse_repository(REPOSITORY)

    if analysis["base_commit"] != EXPECTED_COMMIT:
        raise RuntimeError(
            f"Unexpected repository commit: {analysis['base_commit']}"
        )

    reports = ROOT / "reports"
    reports.mkdir(exist_ok=True)

    (reports / "click_analysis.json").write_text(
        json.dumps(analysis, indent=2),
        encoding="utf-8"
    )

    print(f"Repository: {analysis['name']}")
    print(f"Commit: {analysis['base_commit']}")
    print(f"Python modules: {len(analysis['modules'])}")
    print(f"Functions: {len(analysis['functions'])}")
    print(f"Classes: {len(analysis['classes'])}")

    # 2. Validate task definitions.
    print("\n[2/4] Checking five task definitions...")
    task_metadata = []

    for name in TASK_NAMES:
        task_dir = ROOT / "harbor_tasks" / name
        config_path = task_dir / "task.toml"

        if not config_path.is_file():
            raise FileNotFoundError(config_path)

        config = tomllib.loads(config_path.read_text(encoding="utf-8"))

        task_metadata.append({
            "directory": name,
            "name": config["task"]["name"],
            "description": config["task"]["description"],
            "version": config["task"]["version"],
            "instruction": str(task_dir / "instruction.md"),
        })

        print(f"Verified: {name}")

    # 3. Build all five Harbor packages.
    print("\n[3/4] Building Harbor packages...")
    output_root = ROOT / "generated_tasks"

    obsolete = output_root / "product-search"
    if obsolete.exists():
        shutil.rmtree(obsolete)

    results = build_all_packages(
        TASK_NAMES,
        source_root=ROOT / "harbor_tasks",
        output_root=output_root,
    )

    # 4. Save reproducibility manifest.
    print("\n[4/4] Writing generation manifest...")

    manifest = {
        "factory": "Click Task Factory",
        "repository": "pallets/click",
        "repository_version": "8.5.1",
        "base_commit": analysis["base_commit"],
        "language": "Python",
        "test_framework": "pytest",
        "harbor_version": "0.25.0",
        "analysis": {
            "modules": len(analysis["modules"]),
            "functions": len(analysis["functions"]),
            "classes": len(analysis["classes"]),
            "test_files": len(analysis["test_files"]),
        },
        "generation_method": (
            "Repository analysis followed by automated packaging "
            "of five curated, independently validated feature tasks."
        ),
        "tasks": task_metadata,
        "packages": results,
    }

    manifest_path = output_root / "factory_manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, indent=2),
        encoding="utf-8"
    )

    print("\n" + "=" * 55)
    print("FACTORY COMPLETED")
    print(f"Tasks packaged: {len(results)}")
    print(f"Output: {output_root}")
    print(f"Manifest: {manifest_path}")
    print("=" * 55)


if __name__ == "__main__":
    main()
