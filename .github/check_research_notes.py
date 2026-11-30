"""Check the public disclosures, repository-relative links, and reported Cycle 1 output."""

from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit


DISCLOSURES = (
    "research in progress by ai agents",
    "no solution is claimed.",
    "no human mathematician has reviewed these notes.",
)
LINKS = re.compile(r"\]\(\s*(?:<([^>]+)>|([^\s)]+))|^ {0,3}\[[^\]]+\]:\s*(?:<([^>]+)>|(\S+))", re.M)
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
    def text(file):
        return file.read_text(encoding="utf-8")

    opening = text(root / "README.md").split("\n\n", 2)[1].casefold()
    problems = [f"README opening disclosure missing: {phrase}" for phrase in DISCLOSURES if phrase not in opening]
    for file in sorted(root.rglob("*.md")):
        for match in LINKS.finditer(text(file)):
            target = next(part for part in match.groups() if part is not None)
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            destination = (file.parent / unquote(url.path)).resolve() if url.path else file
            if not destination.is_relative_to(root) or not destination.exists():
                problems.append(f"broken relative link: {file.relative_to(root)} -> {target}")
                continue
            if url.fragment and destination.suffix.lower() == ".md":
                headings = re.findall(r"^#{1,6}\s+(.+)$", text(destination), flags=re.M)
                slugs = {re.sub(r"[^\w -]", "", heading.casefold()).replace(" ", "-") for heading in headings}
                if unquote(url.fragment).casefold() not in slugs:
                    problems.append(f"broken relative link: {file.relative_to(root)} -> {target}")

    reports = text(root / "cycle-01.md")
    for expected in ("eight nonzero unit coefficients in each direction", "disjoint supports", "(2,2)", "(3,1)", "(1,3)"):
        if expected not in reports:
            problems.append(f"Cycle 1 report no longer states: {expected}")

    checker = Path(__file__).resolve()
    scripts = {
        file.relative_to(root).as_posix()
        for pattern in ("*.py", "*.lean")
        for file in root.rglob(pattern)
        if file.resolve() != checker
    }
    if scripts != SCRIPT_OUTPUT.keys():
        problems.append(f"script inventory differs from expected: {sorted(scripts)}")
    for file, expected in SCRIPT_OUTPUT.items():
        if file not in scripts:
            continue
        result = subprocess.run([sys.executable, "-B", file], cwd=root, capture_output=True, text=True, timeout=30)
        if result.returncode or tuple(result.stdout.splitlines()) != expected or result.stderr:
            problems.append(f"reported computation differs: {file} (exit {result.returncode})")
    return problems


def self_test():
    with TemporaryDirectory(prefix="hodge-check-") as folder:
        root = Path(folder).resolve()
        readme = root / "README.md"
        report = root / "cycle-01.md"
        script = root / "weil_fourfold.py"
        opening = "# Notes\n\n" + " ".join(DISCLOSURES) + "\n\n[Cycle](cycle-01.md#result)\n"
        facts = "# Result\n\neight nonzero unit coefficients in each direction, disjoint supports, (2,2), (3,1), (1,3).\n"
        clean_script = "print(" + repr("\n".join(SCRIPT_OUTPUT[script.name])) + ")"
        fixtures = [
            *((readme, opening.replace(phrase, ""), "README opening disclosure missing") for phrase in DISCLOSURES),
            (readme, opening.replace("cycle-01.md", "missing.md"), "broken relative link"),
            (readme, opening.replace("#result", "#absent"), "broken relative link"),
            (report, facts.replace("eight", "seven"), "Cycle 1 report no longer states"),
            (script, clean_script.replace("eight unit coefficients", "seven unit coefficients"), "reported computation differs"),
            (script, "raise SystemExit(2)", "reported computation differs"),
        ]

        def write(path, value):
            path.write_text(value, encoding="utf-8")

        for path, broken, expected in fixtures:
            for target, value in ((readme, opening), (report, facts), (script, clean_script)):
                write(target, value)
            if check(root):
                raise SystemExit("Self-test clean fixture failed")
            write(path, broken)
            errors = check(root)
            if len(errors) != 1 or not errors[0].startswith(expected):
                raise SystemExit(f"Self-test did not reject the intended defect: {errors}")
            print(f"PASS planted defect rejected: {errors[0]}")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    elif not sys.argv[1:]:
        failures = check(Path(__file__).resolve().parent.parent)
        if failures:
            raise SystemExit("\n".join(failures))
        print("PASS opening disclosures, relative links, and exact Cycle 1 output")
    else:
        raise SystemExit("usage: check_research_notes.py [--self-test]")
