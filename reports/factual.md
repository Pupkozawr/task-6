# Результаты проверок

## black

Команда: `black --check --diff src tests scripts vulture_whitelist.py`

Код возврата: 0

```text
All done!   
20 files would be left unchanged.

```

## flake8

Команда: `flake8 src --extend-ignore=CCR001`

Код возврата: 0

```text

```

## complexity

Команда: `flake8 src --max-cognitive-complexity=7 --select=CCR001`

Код возврата: 0

```text

```

## pyrefly

Команда: `pyrefly check`

Код возврата: 0

```text
 INFO Checking project configured at `/home/runner/work/task-6/task-6/pyrefly.toml`
 INFO 0 errors

```

## vulture

Команда: `vulture src vulture_whitelist.py`

Код возврата: 0

```text

```

## bandit

Команда: `bandit -r src`

Код возврата: 0

```text
Run started:2026-12-13 16:49:51.722011+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 591
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16

```

## pytest

Команда: `pytest -q`

Код возврата: 0

```text
........................................................................ [ 90%]
........                                                                 [100%]
80 passed in 6.15s

```
