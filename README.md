# Python Activity-Based Learning

Ten independent beginner Python case studies for a college assignment. Each console program practises computational thinking and solves one selected problem using the syllabus stated in the supplied master prompt. No external packages are required.

> Checked against Python Activity1 case studies.pdf: the 10 case-study numbers, titles and required syllabus match. Case Study 17 now distinguishes consistently weak subjects across both examinations from weaknesses in the latest examination. Numerical policies remain explicitly documented classroom assumptions. Actual output screenshots and the final GitHub upload remain pending.

## Case studies and Windows run commands

Open this folder in VS Code, open Terminal > New Terminal, then run `Set-Location "E:\Python-Activity-Based-Learning"`. Run any command below independently.

| Project | Case study | Command from repository root |
| --- | --- | --- |
| 01 | [Case Study 39 — Multi-Stage Examination Eligibility System](01-Case-Study-39-Exam-Eligibility/problem_statement.md) | `py ".\01-Case-Study-39-Exam-Eligibility\main.py"` |
| 02 | [Case Study 29 — Password Policy Validation Engine](02-Case-Study-29-Password-Validation/problem_statement.md) | `py ".\02-Case-Study-29-Password-Validation\main.py"` |
| 03 | [Case Study 13 — ATM Transaction Sequence Simulation](03-Case-Study-13-ATM-Simulation/problem_statement.md) | `py ".\03-Case-Study-13-ATM-Simulation\main.py"` |
| 04 | [Case Study 17 — Student Performance Trend Analysis](04-Case-Study-17-Student-Performance/problem_statement.md) | `py ".\04-Case-Study-17-Student-Performance\main.py"` |
| 05 | [Case Study 28 — Repeated Transaction Detection](05-Case-Study-28-Transaction-Detection/problem_statement.md) | `py ".\05-Case-Study-28-Transaction-Detection\main.py"` |
| 06 | [Case Study 31 — String-Based Examination Answer Evaluation](06-Case-Study-31-Answer-Evaluation/problem_statement.md) | `py ".\06-Case-Study-31-Answer-Evaluation\main.py"` |
| 07 | [Case Study 35 — Text Compression Using Character Runs](07-Case-Study-35-Text-Compression/problem_statement.md) | `py ".\07-Case-Study-35-Text-Compression\main.py"` |
| 08 | [Case Study 49 — Tuple-Based Product Catalogue Audit](08-Case-Study-49-Product-Catalogue/problem_statement.md) | `py ".\08-Case-Study-49-Product-Catalogue\main.py"` |
| 09 | [Case Study 53 — Food Waste Monitoring System](09-Case-Study-53-Food-Waste/problem_statement.md) | `py ".\09-Case-Study-53-Food-Waste\main.py"` |
| 10 | [Case Study 42 — Student Marks Matrix Analysis](10-Case-Study-42-Student-Marks-Matrix/problem_statement.md) | `py ".\10-Case-Study-42-Student-Marks-Matrix\main.py"` |

## Requirements and installation

To run immediately on this laptop using the interpreter used for verification, enter this once in the VS Code PowerShell terminal, then use `& $python` in place of `py` in any command above:

```powershell
$python = 'C:\Program Files\WindowsApps\OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt\dependencies\python\python.exe'
& $python --version
```

This bundled path is specific to the current machine and can change after an application update. A normal Python 3 installation makes the `py` commands portable.

Use Python 3.10 or later and optionally VS Code with its Python extension. Run `py --version` to check the interpreter. If `py` is unavailable, select an installed Python 3 interpreter in VS Code, open a main.py and choose Run Python File in Terminal. The solution files need only standard Python; there are no package-install commands.

On the current machine, the default `python` command points to the Windows Store alias and `py` reports no installed Python. Verification used the Python interpreter bundled with the work environment. Install or configure a Python 3 interpreter for your own VS Code runs.

## Syllabus coverage

Computational thinking, algorithms, Mermaid flowcharts, pseudocode, variables, basic data types, operators, conditions, loops, strings, lists, nested lists, tuples, tuple operations and tuple unpacking. Character-run output practises repeated-character patterns; separate decorative pattern exercises are unnecessary for these selected problems. The main.py files contain no functions, classes, imports, dictionaries, sets, comprehensions, exception handling or file operations.

## Repository structure

The current workspace is the root. It contains exactly these 10 independent project folders:

- `01-Case-Study-39-Exam-Eligibility/`
- `02-Case-Study-29-Password-Validation/`
- `03-Case-Study-13-ATM-Simulation/`
- `04-Case-Study-17-Student-Performance/`
- `05-Case-Study-28-Transaction-Detection/`
- `06-Case-Study-31-Answer-Evaluation/`
- `07-Case-Study-35-Text-Compression/`
- `08-Case-Study-49-Product-Catalogue/`
- `09-Case-Study-53-Food-Waste/`
- `10-Case-Study-42-Student-Marks-Matrix/`

Root files: `README.md` (overview and commands), `VERIFICATION.md` (execution results) and `PDF_COMPLIANCE.md` (mapping to college instructions). Each project contains:

| File | Purpose |
| --- | --- |
| main.py | Independent interactive solution |
| problem_statement.md | Problem and source scope |
| objectives_and_assumptions.md | Learning goals, input limits and example policies |
| algorithm.md | Numbered solution steps |
| flowchart.md | Mermaid decision and process flowchart |
| pseudocode.md | Structured language-independent logic matching the source |
| test_cases.md | At least five executed normal, boundary and invalid-input scenarios |
| sample_input.txt | Input lines for the demonstrated run |
| sample_output.txt | Captured stdout from that run |
| conclusion.md | Learning outcome |
| screenshots/README.md | Instructions for capturing real terminal output |

## Screenshots and sample runs

Run the chosen program interactively. Enter the lines from its sample_input.txt at the prompts. Compare labelled results with sample_output.txt; the saved file excludes the input echo that a real terminal displays. Use Windows + Shift + S and save captures inside that project’s screenshots folder. Capture normal, boundary and invalid scenarios as applicable. Screenshots have not been fabricated or captured in this build.

## Validation

64 scenarios were executed successfully across all 10 programs. Each sample was replayed and matched its captured output. See [VERIFICATION.md](VERIFICATION.md) and the individual test_cases.md files. Invalid numeric text is checked before conversion; most fields reprompt, while invalid ATM transactions and catalogue records are rejected and reported as part of their case-study workflow.

## Academic submission checklist

- [x] Exactly 10 separate projects in one workspace root.
- [x] Independent basic-Python main.py files with no external packages.
- [x] Individual objectives, assumptions, algorithms, flowcharts, pseudocode and conclusions.
- [x] At least five executed test cases and captured sample output per project.
- [x] Screenshot folders and capture instructions.
- [x] Check selected case numbers, titles, required features and syllabus against the original college PDF.
- [x] Correct consistently weak subject detection and test its boundaries.
- [ ] Capture actual output screenshots for every project.
- [ ] Add student identity and any required college cover sheet to the final submission.
- [ ] Create one GitHub repository and upload only when you are ready; nothing has been published automatically.
