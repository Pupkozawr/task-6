import os
from pathlib import Path
import subprocess
import sys


def main():
    output = Path(sys.argv[1] if len(sys.argv) > 1 else "reports/factual.md")
    checks = [
        (
            "black",
            [
                "black",
                "--check",
                "--diff",
                "src",
                "tests",
                "scripts",
                "vulture_whitelist.py",
            ],
        ),
        ("flake8", ["flake8", "src", "--extend-ignore=CCR001"]),
        (
            "complexity",
            ["flake8", "src", "--max-cognitive-complexity=7", "--select=CCR001"],
        ),
        ("pyrefly", ["pyrefly", "check"]),
        ("vulture", ["vulture", "src", "vulture_whitelist.py"]),
        ("bandit", ["bandit", "-r", "src"]),
        ("pytest", ["pytest", "-q"]),
    ]
    sections = ["# Результаты проверок\n"]
    codes = []
    for name, args in checks:
        result = subprocess.run(
            [sys.executable, "-m", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        codes.append(result.returncode)
        sections.append(
            f'## {name}\n\nКоманда: `{ " ".join(args) }`\n\nКод возврата: {result.returncode}\n\n```text\n{result.stdout}{result.stderr}\n```\n'
        )
        print(f"{name}: {result.returncode}", flush=True)
    output.parent.mkdir(exist_ok=True, parents=True)
    report = "\n".join(sections).translate(
        {0x2014: "-", 0x2013: "-", 0x2728: None, 0x1F370: None}
    )
    output.write_text(report, encoding="utf-8")
    if summary := os.getenv("GITHUB_STEP_SUMMARY"):
        with open(summary, "a", encoding="utf-8") as stream:
            stream.write(report)
    return int(any(codes))


if __name__ == "__main__":
    sys.exit(main())
