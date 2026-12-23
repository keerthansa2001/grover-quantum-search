"""Offline checks: compile notebooks and verify result cells use the current job."""
import json
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]


def cells(filename):
    notebook = json.loads((ROOT / filename).read_text())
    return ["".join(c["source"]) for c in notebook["cells"] if c["cell_type"] == "code"]


class NotebookTests(unittest.TestCase):
    def test_compile(self):
        for filename in ("groverQ1.ipynb", "GroverQ2.ipynb", "GroverQ3.ipynb"):
            for source in cells(filename):
                compile(source, filename, "exec")

    def test_current_job_retrieval(self):
        class Job:
            def result(self):
                return [SimpleNamespace(data=SimpleNamespace(c=SimpleNamespace(get_counts=lambda: {"101": 42})))]

            def job_id(self):
                return "current-job"

            def status(self):
                return "DONE"

        for filename in ("GroverQ2.ipynb", "GroverQ3.ipynb"):
            code = next(c for c in cells(filename) if "job.result()" in c)
            job = Job()
            scope = {"job": job, "backend": SimpleNamespace(name="mock-backend")}
            exec(code, scope)
            self.assertIs(scope["job"], job)
            self.assertEqual(scope["counts"], {"101": 42})

    def test_q2_figure_is_saved_from_current_circuit(self):
        drawn = []
        figure = SimpleNamespace(savefig=lambda *args, **kwargs: drawn.append("saved"))
        class Circuit:
            def __init__(self, *args): pass
            def h(self, *args): pass
            def append(self, *args): pass
            def barrier(self): pass
            def measure(self, *args): pass
            def draw(self, *args): return figure
        source = next(c for c in cells("GroverQ2.ipynb") if 'fig.savefig("Q2_Grover_Circuit.png"' in c)
        scope = {"QuantumCircuit": Circuit, "ora_gate": object(), "diff_gate": object(),
                 "display": lambda fig: self.assertIs(fig, figure),
                 "plt": SimpleNamespace(close=lambda fig: self.assertIs(fig, figure))}
        exec(source, scope)
        self.assertEqual(drawn, ["saved"])

    def test_historical_counts(self):
        results = json.loads((ROOT / "results/historical_counts.json").read_text())
        for name, count in [("two_qubit", 1000), ("three_qubit", 797), ("provided_sat_oracle", 667)]:
            data = results[name]
            self.assertEqual(sum(data["counts"].values()), 1000)
            self.assertEqual(data["counts"][data["target"]], count)


if __name__ == "__main__":
    unittest.main()
