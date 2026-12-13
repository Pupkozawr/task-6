from pathlib import Path
import subprocess
import sys


def main():
    sections = ["# Дополнительный анализ tests/\n"]
    for args in (["vulture", "src", "tests"], ["bandit", "-r", "tests"]):
        result = subprocess.run(
            [sys.executable, "-m", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        sections.append(
            f'## {args[0]}\n\n`{" ".join(args)}`; exit={result.returncode}\n\n'
            f"```text\n{result.stdout}{result.stderr}\n```\n"
        )
        expected = (0, 3) if args[0] == "vulture" else (0, 1)
        if result.returncode not in expected:
            raise RuntimeError(f"Analyzer failed: {args}: {result.returncode}")
    Path("reports/tests-analysis.md").write_text("\n".join(sections), encoding="utf-8")


if __name__ == "__main__":
    main()
