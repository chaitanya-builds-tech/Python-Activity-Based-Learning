# Verification report

Reverified against Python Activity1 case studies.pdf using Python 3.12.14.

| Project | Executed scenarios | Result |
| --- | ---: | --- |
| 01-Case-Study-39-Exam-Eligibility | 5 | PASS |
| 02-Case-Study-29-Password-Validation | 6 | PASS |
| 03-Case-Study-13-ATM-Simulation | 6 | PASS |
| 04-Case-Study-17-Student-Performance | 10 | PASS |
| 05-Case-Study-28-Transaction-Detection | 6 | PASS |
| 06-Case-Study-31-Answer-Evaluation | 6 | PASS |
| 07-Case-Study-35-Text-Compression | 7 | PASS |
| 08-Case-Study-49-Product-Catalogue | 6 | PASS |
| 09-Case-Study-53-Food-Waste | 6 | PASS |
| 10-Case-Study-42-Student-Marks-Matrix | 6 | PASS |

64 scenarios passed. Ten saved samples were replayed and matched actual stdout. All ten sources passed syntax-tree checks for prohibited constructs; all required written documents exist. Algorithms, pseudocode and Mermaid flowcharts were checked against the program logic; visual GitHub Mermaid rendering has not been tested.

Case Study 17 correction: current marks below 40 flag a latest weakness; previous AND current marks below 40 flag consistent weakness. Four new tests cover both exams weak, latest-only weakness, recovery and exactly-40 boundary.

See PDF_COMPLIANCE.md for the mapping to PDF pages and requirements. Real output screenshots, GitHub upload and link submission remain pending. No GitHub actions were taken.
