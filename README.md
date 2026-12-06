# LeetCode Daily AI Agent

[![LeetCode Daily AI Agent](https://github.com/Likithaswini05/LeetCode-Daily/actions/workflows/daily.yml/badge.svg)](https://github.com/Likithaswini05/LeetCode-Daily/actions/workflows/daily.yml)

An automated Python + Groq AI learning assistant that selects **3 curated coding interview problems per day**, generates clean Python solutions with beginner-friendly explanations, validates and tests every solution in an isolated subprocess, tracks your daily progress, and commits passing solutions to GitHub.

> **Important:** This project does **not** log in to LeetCode, scrape LeetCode, or auto-submit solutions. Review each generated solution and explanation, then submit manually on [LeetCode](https://leetcode.com/) using your own account ([likiithaswini](https://leetcode.com/u/likiithaswini/)).

---

## Table of Contents

- [Project Overview](#project-overview)
- [Features](#features)
- [Architecture](#architecture)
- [Project Folder Structure](#project-folder-structure)
- [Technologies Used](#technologies-used)
- [Installation Instructions (Windows)](#installation-instructions-windows)
- [Virtual Environment Setup](#virtual-environment-setup)
- [Groq API Key Configuration](#groq-api-key-configuration)
- [Local Execution Instructions](#local-execution-instructions)
- [GitHub Actions Setup](#github-actions-setup)
- [How to Add New LeetCode Problems](#how-to-add-new-leetcode-problems)
- [Example Generated Solution](#example-generated-solution)
- [Sandbox Security & Limitations](#sandbox-security--limitations)
- [Troubleshooting](#troubleshooting)
- [Future Enhancements](#future-enhancements)

---

## Project Overview

Staying consistent with coding interview practice is easier when problems, clean Python solutions, walkthroughs, and test cases are prepared for you every day.

Every day at **6:47 PM IST** (or whenever you trigger it manually), **LeetCode Daily AI Agent**:
1. Picks 3 unsolved problems from `problem_bank/problems.json`.
2. Calls the **Groq API** (`openai/gpt-oss-120b` by default, configurable via `GROQ_MODEL`) to generate a Python solution, algorithm name, beginner-friendly explanation, step-by-step example walkthrough, Big-O complexity, and edge-case tests.
3. Checks the generated code against a strict AST safety allowlist.
4. Runs all official problem examples and AI-generated edge cases in an isolated Python subprocess with timeouts.
5. Automatically retries with failure feedback if a generated solution fails validation or tests.
6. Saves only verified passing solutions to `solutions/YYYY-MM-DD/` and updates `progress.json`.

---

## Features

- **3 Problems Per Day:** Selects 3 problems from a curated bank of 30+ classic interview problems with LeetCode links.
- **Duplicate Problem Prevention:** Tracks solved problem IDs in `progress.json` so problems are never repeated.
- **Groq AI Integration:** Uses the official `groq` Python SDK with automatic retries for rate limits, timeouts, and transient network errors.
- **Self-Healing Generation:** If generated code fails syntax, safety, or test checks, the error details are sent back to Groq to fix and retry (up to 3 attempts).
- **Isolated Subprocess Testing:** Executes generated code in `python -I` (isolated mode) with a stripped environment (no `GROQ_API_KEY`), restricted built-ins, wall-clock timeouts, and POSIX resource limits on Linux.
- **Beginner-Friendly Output:** Saves `solution.py`, `explanation.md` (with 10 structured learning sections), and `result.json` for every passing problem.
- **Automated Daily Commits:** Runs on GitHub Actions every day at **6:47 PM IST (13:17 UTC)** and commits only when new files change.

---

## Architecture

```text
+--------------------------+
| problem_bank/problems.json|
+------------+-------------+
             |
             v
+--------------------------+      reads/updates      +---------------+
|     src/progress.py      | <---------------------> | progress.json |
| (duplicate prevention)   |                         +---------------+
+------------+-------------+
             | 3 unsolved problems
             v
+--------------------------+
|     src/generator.py     | <--- Groq API (JSON mode + retry/repair)
+------------+-------------+
             | generated code + tests
             v
+--------------------------+
|     src/validator.py     | <--- AST allowlist + syntax check
+------------+-------------+
             | validated AST
             v
+--------------------------+
|      src/tester.py       | <--- Isolated `python -I` subprocess + timeout
+------------+-------------+
             | all tests pass?
             |--- No  --> retry via src/generator.py (with error feedback)
             |--- Yes --> save to solutions/YYYY-MM-DD/NN-<slug>/
```

---

## Project Folder Structure

```text
LeetCode-Daily/
├── .github/
│   └── workflows/
│       └── daily.yml           # Daily GitHub Actions schedule (6:47 PM IST)
├── problem_bank/
│   └── problems.json           # Curated list of 30+ LeetCode problems
├── solutions/                  # Auto-generated daily folders (YYYY-MM-DD/)
├── src/
│   ├── __init__.py
│   ├── agent.py                # Main CLI orchestrator
│   ├── generator.py            # Groq SDK integration, retries & self-repair
│   ├── progress.py             # Problem selection & duplicate prevention
│   ├── tester.py               # Isolated subprocess test runner
│   └── validator.py            # Python syntax & AST safety allowlist
├── tests/
│   ├── test_agent.py           # Validation & end-to-end mocked workflow tests
│   ├── test_generator.py       # Retry, auth error, and repair loop tests
│   ├── test_progress.py        # Duplicate prevention & bank validation tests
│   ├── test_tester.py          # Subprocess isolation & timeout tests
│   └── test_validator.py       # AST safety allowlist tests
├── .env.example                # Environment variable template
├── .gitignore                  # Ignores .env, .venv, caches, temp files
├── progress.json               # Tracks solved problems and daily history
├── requirements.txt            # Python dependencies
└── README.md
```

---

## Technologies Used

- **Python 3.11**
- **Groq Python SDK (`groq`)** — fast LLM inference for structured JSON solution generation
- **python-dotenv** — local `.env` environment loading
- **Python `ast` & `subprocess`** — static code safety validation and isolated test execution
- **Python `unittest`** — automated unit and integration test suite
- **GitHub Actions** — scheduled daily automation (`cron`) and `workflow_dispatch`

---

## Installation Instructions (Windows)

1. Install **Python 3.11** from [python.org](https://www.python.org/downloads/) (check **"Add python.exe to PATH"** during installation).
2. Install **Git** from [git-scm.com](https://git-scm.com/download/win).
3. Clone your repository and open it:

```powershell
git clone https://github.com/Likithaswini05/LeetCode-Daily.git
cd LeetCode-Daily
```

---

## Virtual Environment Setup

Create and activate a Python 3.11 virtual environment inside the project folder:

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

> If PowerShell blocks script activation, run:
> `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

---

## Groq API Key Configuration

1. Sign in at [Groq Console](https://console.groq.com/keys) and create a new API key.
2. Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

3. Open `.env` and set your key:

```env
GROQ_API_KEY=gsk_your_real_key_here
GROQ_MODEL=openai/gpt-oss-120b
LEETCODE_TIMEZONE=Asia/Kolkata
SOLUTION_TIMEOUT_SECONDS=5
```

> **Security Rule:** `.env` is listed in `.gitignore`. Never commit `.env` or paste your API key into any Python file or GitHub workflow file.

---

## Local Execution Instructions

Run the full unit test suite first:

```powershell
python -m unittest discover -s tests -v
```

Run the daily AI agent to generate and verify 3 problems:

```powershell
python -m src.agent
```

Check the generated files inside `solutions/<YYYY-MM-DD>/`.

---

## GitHub Actions Setup

1. Open your repository on GitHub: `https://github.com/Likithaswini05/LeetCode-Daily`
2. Go to **Settings → Secrets and variables → Actions → New repository secret**.
3. Create a repository secret:
   - **Name:** `GROQ_API_KEY`
   - **Secret:** your Groq API key
4. Go to **Settings → Actions → General → Workflow permissions**, select **Read and write permissions**, and save.
5. Go to the **Actions** tab → **LeetCode Daily AI Agent** → click **Run workflow** to test immediately.

The workflow is scheduled to run automatically every day at **6:47 PM IST** (`17 13 * * *` UTC) and uses `concurrency` so overlapping runs cannot corrupt `progress.json`.

---

## How to Add New LeetCode Problems

Edit `problem_bank/problems.json` and append a new JSON object with a unique `id`:

```json
{
  "id": "invert-binary-tree-array",
  "title": "Valid Mountain Array",
  "url": "https://leetcode.com/problems/valid-mountain-array/",
  "difficulty": "Easy",
  "statement": "Given an array of integers arr, return true if and only if it is a valid mountain array.",
  "examples": [
    {
      "input": [[2, 1]],
      "output": false
    },
    {
      "input": [[0, 3, 2, 1]],
      "output": true
    }
  ]
}
```

Keep inputs and outputs as standard JSON types (`int`, `float`, `str`, `bool`, `list`, `dict`) so `solve(*args)` can be tested cleanly.

---

## Example Generated Solution

Each passing problem creates a folder such as `solutions/2026-12-06/01-two-sum/` with `solution.py`, `explanation.md`, and `result.json`:

**`solution.py`**
```python
def solve(nums, target):
    seen = {}
    for index, value in enumerate(nums):
        needed = target - value
        if needed in seen:
            return [seen[needed], index]
        seen[value] = index
```

**`explanation.md`** includes:
- Problem title and clickable LeetCode link
- Difficulty and Algorithm used (`Hash Map (One-Pass)`)
- Problem description
- Beginner-friendly explanation
- Step-by-step example walkthrough
- Time complexity (`O(n)`) and Space complexity (`O(n)`)
- Python solution code
- Test cases table showing official examples + edge cases and pass/fail status

---

## Sandbox Security & Limitations

Generated code is untrusted code and goes through multiple defense-in-depth checks before and during testing:
- **AST Allowlist (`src/validator.py`):** Rejects `import` statements, classes, dunder attributes (`__class__`, etc.), `eval`, `exec`, `open`, `getattr`, and top-level side effects.
- **Isolated Subprocess (`src/tester.py`):** Runs tests in `python -I` inside a temporary directory with a sanitized environment (`GROQ_API_KEY` is stripped) and restricted `__builtins__`.
- **Timeouts & Resource Limits:** Enforces a wall-clock timeout on all platforms and POSIX `resource.setrlimit` (`RLIMIT_CPU`, `RLIMIT_FSIZE`, `RLIMIT_AS`) on Linux/GitHub Actions.
- **Known Limitations:** This subprocess runner is **not** a kernel container, VM, or seccomp jail. On Windows, POSIX `resource.setrlimit` memory limits are not available, so memory safety relies on the AST allowlist and execution timeout.

---

## Troubleshooting

- **`ERROR: GROQ_API_KEY is missing`**: Make sure `.env` exists locally (copied from `.env.example`) or `GROQ_API_KEY` is saved under GitHub Repository Secrets.
- **`Not enough unsolved problems left to avoid duplicates`**: You solved all problems in `problem_bank/problems.json`. Add new problems to continue without repeats.
- **`Groq authentication failed`**: Regenerate your API key at `https://console.groq.com/keys` and update `.env` / GitHub Secrets.
- **GitHub Actions `git push` permission error (403)**: Enable **Read and write permissions** under **Settings → Actions → General → Workflow permissions**.
- **Scheduled workflow didn't run at the exact minute**: GitHub Actions `cron` jobs can experience a short queue delay during peak UTC hours. Also, GitHub disables scheduled workflows on public repos after 60 days without commits.

---

## Future Enhancements

- Add topic tags (Arrays, DP, Graphs, Sliding Window) and daily difficulty mixing (e.g., 2 Easy + 1 Medium).
- Support custom helper data structures (`ListNode`, `TreeNode`) in the sandboxed runner for linked-list and binary-tree problems.
- Generate a cumulative weekly or monthly progress summary in the root `README.md` or `STATS.md`.
- Add optional notification support (email / Discord / Telegram) after daily runs.
