from pathlib import Path
import ast
import subprocess


def analyse_repository(repo_path):
    root = Path(repo_path)
    source_dir = root / "src"
    tests_dir = root / "tests"

    modules = []
    functions = []
    classes = []
    test_files = []

    for file in source_dir.rglob("*.py"):
        try:
            tree = ast.parse(file.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue

        modules.append(str(file.relative_to(root)))

        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                functions.append({
                    "name": node.name,
                    "module": str(file.relative_to(root)),
                    "docstring": ast.get_docstring(node) or ""
                })
            elif isinstance(node, ast.ClassDef):
                classes.append({
                    "name": node.name,
                    "module": str(file.relative_to(root))
                })

    test_files = [str(f.relative_to(root)) for f in tests_dir.rglob("test_*.py")]

    commit = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()

    return {
        "name": root.name,
        "base_commit": commit,
        "modules": modules,
        "functions": functions,
        "classes": classes,
        "test_files": test_files
    }