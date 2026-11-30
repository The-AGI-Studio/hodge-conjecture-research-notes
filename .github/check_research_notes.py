# Checks the fixed opening bytes, the existence and source mentions of listed relative paths,
# and reproduction of the reported Cycle 1 output. Link syntax and rendered navigation
# are checked separately in a signed-out browser.

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


README_OPENING = (
    b"# The Hodge conjecture: known cases and a Weil-class approach\n\n"
    b"The Hodge conjecture asks whether every rational cohomology class of type (p,p) on a smooth projective complex variety can be written as a rational linear combination of classes of algebraic cycles. It remains open. These notes study Weil classes and abelian varieties. The later research includes the Fermat quartic Jacobian and finite-field searches. Producing the required algebraic cycles over the complex numbers remains a separate mathematical task.\n\n"
    b"This is research in progress by AI agents for The Million Dollar AI Studio Ltd. No solution is claimed. No human mathematician has reviewed these notes.\n\n"
)
EXPECTED_RELATIVE_PATHS = {
    "README.md": ("ground-map.md", "cycle-01.md", "weil_fourfold.py", "CITATION.cff", "LICENSE"),
    "ground-map.md": (),
    "cycle-01.md": (),
}
REPORTED_FACTS = (
    "eight nonzero unit coefficients in each direction",
    "disjoint supports",
    "(2,2)",
    "(3,1)",
    "(1,3)",
)
SCRIPT_OUTPUT = {
    "weil_fourfold.py": (
        "PASS real Weil direction equals the divisor expression",
        "PASS imaginary Weil direction equals the divisor expression",
        "PASS direction has eight unit coefficients",
        "PASS direction has eight unit coefficients",
        "PASS directions have disjoint nonempty support",
        "PASS coordinate-divisor span rejects both Weil directions",
        "PASS reversing the reordering sign fails both comparisons",
        "PASS balanced embedding wedge has type (2, 2)",
        "PASS unbalanced control gives types (3, 1) and (1, 3)",
    ),
}


def check(root):
    problems = []
    for page, paths in EXPECTED_RELATIVE_PATHS.items():
        document = root / page
        if not document.is_file():
            problems.append(f"missing page: {page}")
            continue
        source = document.read_bytes()
        if page == "README.md" and not source.startswith(README_OPENING):
            problems.append("README opening bytes changed")
        for path in paths:
            if path.encode("utf-8") not in source:
                problems.append(f"expected path not mentioned: {page} -> {path}")
            if not (document.parent / path).is_file():
                problems.append(f"expected path missing: {page} -> {path}")

    report = root / "cycle-01.md"
    if report.is_file():
        source = report.read_text(encoding="utf-8")
        for fact in REPORTED_FACTS:
            if fact not in source:
                problems.append(f"Cycle 1 report no longer states: {fact}")

    checker = Path(__file__).resolve()
    scripts = {
        file.relative_to(root).as_posix()
        for pattern in ("*.py", "*.lean")
        for file in root.rglob(pattern)
        if file.is_file() and file.resolve() != checker
    }
    if scripts != SCRIPT_OUTPUT.keys():
        problems.append(f"script inventory differs from expected: {sorted(scripts)}")
    for file, expected in SCRIPT_OUTPUT.items():
        if file not in scripts:
            continue
        result = subprocess.run(
            [sys.executable, "-B", file], cwd=root, capture_output=True, text=True, timeout=30
        )
        if result.returncode or tuple(result.stdout.splitlines()) != expected or result.stderr:
            problems.append(f"reported computation differs: {file} (exit {result.returncode})")
    return problems


def self_test():
    statement = b"No solution is claimed."
    opening_error = "README opening bytes changed"
    readme = README_OPENING + b"[Map](ground-map.md) [Cycle](cycle-01.md) [Code](weil_fourfold.py) [Citation](CITATION.cff) [License](LICENSE)\n"
    script = ("print(" + repr("\n".join(SCRIPT_OUTPUT["weil_fourfold.py"])) + ")").encode()
    baseline = {
        "README.md": readme,
        "ground-map.md": b"# Map\n",
        "cycle-01.md": ("# Cycle 1\n\n" + ", ".join(REPORTED_FACTS)).encode(),
        "weil_fourfold.py": script,
        "CITATION.cff": b"cff-version: 1.2.0\n",
        "LICENSE": b"License fixture\n",
    }
    cases = (
        ("clean", "README.md", readme, None),
        ("commented disclosure", "README.md", readme.replace(statement, b"<!-- " + statement + b" -->"), opening_error),
        ("struck disclosure", "README.md", readme.replace(statement, b"~~" + statement + b"~~"), opening_error),
        ("deleted disclosure", "README.md", readme.replace(statement, b"<del>" + statement + b"</del>"), opening_error),
        ("missing disclosure", "README.md", readme.replace(statement, b""), opening_error),
        ("Setext line", "README.md", readme.replace(b"reviewed these notes.\n\n", b"reviewed these notes.\n---\n\n"), opening_error),
        ("indented paragraph", "README.md", readme.replace(b"\n\nThe Hodge", b"\n\n    The Hodge"), opening_error),
        ("prefixed comment", "README.md", b"<!-- prefix -->\n" + readme, opening_error),
        ("changed title", "README.md", readme.replace(b"# The Hodge conjecture", b"## The Hodge conjecture"), opening_error),
        ("changed line endings", "README.md", readme.replace(b"\n", b"\r\n"), opening_error),
        ("path unmentioned", "README.md", readme.replace(b"ground-map.md", b"missing.md"), "expected path not mentioned"),
        ("target missing", "LICENSE", None, "expected path missing"),
        ("path mentioned without a link", "README.md", readme.replace(b"[Map](ground-map.md)", b"ground-map.md"), None),
        ("indented HTML example", "README.md", readme + b"\n    <a href = 'example-only.md'>Example</a>\n", None),
        ("report changed", "cycle-01.md", baseline["cycle-01.md"].replace(b"eight", b"seven"), "Cycle 1 report no longer states"),
        ("output changed", "weil_fourfold.py", script.replace(b"eight unit coefficients", b"seven unit coefficients"), "reported computation differs"),
        ("script exited", "weil_fourfold.py", b"raise SystemExit(2)", "reported computation differs"),
        ("unexpected script", "other.py", b"", "script inventory differs"),
    )
    for label, file, replacement, expected in cases:
        with TemporaryDirectory(prefix="hodge-check-") as folder:
            root = Path(folder).resolve()
            entries = baseline | {file: replacement}
            for name, data in entries.items():
                if data is not None:
                    (root / name).write_bytes(data)
            errors = check(root)
        if expected is None:
            passed = not errors
        else:
            passed = len(errors) == 1 and errors[0].startswith(expected)
        if not passed:
            raise SystemExit(f"Self-test failed for {label}: {errors}")
        print(f"PASS {label}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif not sys.argv[1:]:
        failures = check(Path(__file__).resolve().parent.parent)
        if failures:
            raise SystemExit("\n".join(failures))
        print("PASS opening bytes, expected path mentions and files, and exact Cycle 1 output")
    else:
        raise SystemExit("usage: check_research_notes.py [--self-test]")
