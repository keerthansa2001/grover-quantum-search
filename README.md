# Grover's Algorithm in Qiskit

Academic quantum-computing experiments by Keerthan Suresh, demonstrating phase oracles, diffusion operators, amplitude amplification, and measurement on both an ideal simulator and IBM Quantum processors.

## Historical experiment results

All experiments used 1,000 shots.

| Experiment | Target | Backend (recorded) | Grover iterations | Measured target frequency | Ideal target probability |
|---|---|---|---:|---:|---:|
| Two-qubit search | `10` | Qiskit AerSimulator | 1 | 1000/1000 (100%) | 100% |
| Three-qubit search | `101` | IBM Kingston | 2 | 797/1000 (79.7%) | 94.53% |
| Provided 3-SAT oracle | `101` | IBM Fez | 1 | 667/1000 (66.7%) | 78.125% |

Hardware figures reproduce the archived notebook/report observations, not fresh hardware jobs. Ideal probabilities are independently calculated from the corresponding original gate sequences. The Q2 archive labels the result IBM Kingston, but retrieves a historical job ID different from the one printed on submission; its actual hardware provenance has not been independently verified. The current notebook uses the submitted job directly.

## Two-qubit search

![Two-qubit circuit](figures/Grover_2Q_Circuit.png)

![Two-qubit measurement histogram](figures/Grover_2Q_Results.png)

## Three-qubit search

![Three-qubit circuit](figures/Q2_Grover_Circuit.png)

![Three-qubit recorded hardware measurements](figures/Q2_Grover_Real_Results.png)

## Provided 3-SAT oracle experiment

![Provided 3-SAT circuit](figures/Q3_SAT_Circuit.png)

![Recorded IBM Fez measurements](figures/Q3_SAT_Real_Hardware.png)

## Run locally

Python 3.12 is recommended. The notebooks were originally developed in a Python 3.12 quantum-computing environment.

```bash
python -m venv .venv
# macOS/Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook
```

- `groverQ1.ipynb`: run locally using AerSimulator; no IBM account is needed.
- `GroverQ2.ipynb`: construct the three-qubit circuit, authenticate, select an available device, transpile, submit and wait for the current job.
- `GroverQ3.ipynb`: original instructor-provided oracle experiment, unchanged in its circuit and CNF content. Run after setting up IBM Quantum credentials in Q2, or configure your own account first.

For real hardware, use your own IBM Quantum credentials. Q2 prompts via `getpass` and saves an account in the local Qiskit configuration; it may overwrite the existing default account as in the original notebook. Never commit account tokens. Hardware jobs consume your available allocation and may take time to complete. The backend is selected dynamically, so a rerun may use a different processor. Results are collected through `job.result()` on the job returned by the current submission rather than retrieving a hardcoded historical job ID.

The corrected notebooks' syntax and job-result flow have been checked with local tests. The environment did not contain Qiskit, so the notebooks have not been fully rerun with Qiskit or IBM Quantum hardware here. See [historical measurement counts](results/historical_counts.json) and the [original report with student ID removed](docs/Grover_Report.pdf) for the archived output.

## Future work

- Derive the phase oracle directly from DIMACS-CNF clauses. The original instructor-provided oracle marks `101`; classical evaluation of the supplied CNF produces satisfying search-register states `000`, `001`, and `100` (Qiskit's q2-q1-q0 bit ordering). The original graded circuit and output are intentionally preserved, and should not be interpreted as an exhaustive or correct CNF SAT solver.
- Compare repeated hardware runs, transpilation strategies, and noise mitigation using documented backend and job provenance.
- Update the hardware submission API in a future release, because the original SamplerV2 API was deprecated in the archived runtime version.

## Repository contents

- Three Jupyter notebooks and original `question3.cnf`.
- Original experimental diagrams and histograms; Q2's circuit figure was recovered from the original inline circuit output because the named PNG was a histogram.
- Recorded measurement counts, redacted academic report, and a small offline verification test suite.

Run the offline checks with `python -m unittest discover -s tests -v` (standard library only).
