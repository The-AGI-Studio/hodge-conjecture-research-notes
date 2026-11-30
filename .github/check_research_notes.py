"""Check the public disclosures, repository-relative links, and reported Cycle 1 output."""

from html.parser import HTMLParser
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
# Scan only prose, never the source of a fenced example or an HTML comment.
COMMENTS = re.compile(r"<!--.*?(?:-->|\Z)", re.S)
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(?<!\x60)(\x60+)(?!\x60).*?(?<!\x60)\1(?!\x60)", re.S)
DESTINATION = r"<([^>\n]+)>|((?:\\.|[^\s()\\]|\([^\s()]*\))*)"
TITLE = r"""(?:\s+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?"""
INLINE_LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(\s*(?:" + DESTINATION + r")" + TITLE + r"\s*\)")
REFERENCE = re.compile(r"^ {0,3}\[(?!\^)[^\]\n]+\]:\s*(?:" + DESTINATION + r")" + TITLE + r"\s*$", re.M)
HEADINGS = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+)$", re.M)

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


class MarkdownHTML(HTMLParser):
    """Read HTML attributes and visible text from a Markdown fragment."""

    VOID = frozenset("area base br col embed hr img input link meta param source track wbr".split())
    HIDDEN = frozenset("details script style template title head".split())
    BLOCK = frozenset("p div h1 h2 h3 h4 h5 h6 blockquote table ul ol hr".split())

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.anchors = set()
        self.visible = []
        self.hidden = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag in ("a", "area"):
            self.links.extend(value.strip() for key, value in attrs if key == "href" and value is not None)
        if attributes.get("id"):
            self.anchors.add(attributes["id"].casefold())
        if tag == "a" and attributes.get("name"):
            self.anchors.add(attributes["name"].casefold())
        if self.hidden or tag in self.HIDDEN or "hidden" in attributes or "style" in attributes:
            if tag not in self.VOID:
                self.hidden.append(tag)
        elif tag in self.BLOCK:
            self.visible.append("\n\n")
        elif tag == "br":
            self.visible.append(" ")

    def handle_endtag(self, tag):
        if tag in self.hidden:
            while self.hidden.pop() != tag:
                pass
        if not self.hidden and tag in self.BLOCK:
            self.visible.append("\n\n")

    def handle_data(self, data):
        if not self.hidden:
            self.visible.append(data)


def markdown_prose(source):
    lines = []
    fence = None
    for line in source.splitlines():
        match = FENCE.match(line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
        elif match:
            lines.append("")
            fence = match[1]
        else:
            lines.append(line)
    return COMMENTS.sub(" ", "\n".join(lines))


def opening_text(source):
    # The repository has one Markdown title followed by an opening prose paragraph.
    after_title = re.sub(r"\A\s*#[ \t]+[^\n]+\n", "", source, count=1)
    after_title = re.sub(r"\A(?:[ \t]*\n)+", "", after_title)
    block = re.split(r"\n[ \t]*\n", after_title, maxsplit=1)[0]
    if not block or re.match(r"^(?: {4}|\t| {0,3}(?:[#>]|[-+*][ \t]|\d+[.)][ \t]))", block):
        return ""
    block = REFERENCE.sub("", block)
    block = INLINE_CODE.sub(" ", block)
    block = INLINE_LINK.sub(lambda m: " " if m[1] else m[2], block)
    block = re.sub(r"!\[[^\]\n]*\](?:\[[^\]\n]*\])?", " ", block)
    html = MarkdownHTML(block)
    visible = "".join(html.visible).lstrip()
    paragraph = re.split(r"\n[ \t]*\n", visible, maxsplit=1)[0]
    return " ".join(paragraph.replace("**", "").replace("__", "").casefold().split())


def relative_targets(source):
    link_text = INLINE_CODE.sub(" ", source)
    for match in INLINE_LINK.finditer(link_text):
        yield match[3] if match[3] is not None else match[4]
    for match in REFERENCE.finditer(link_text):
        yield match[1] if match[1] is not None else match[2]
    yield from MarkdownHTML(link_text).links


def heading_anchors(source):
    anchors = MarkdownHTML(source).anchors
    used = set()
    for title in HEADINGS.findall(source):
        text = "".join(MarkdownHTML(INLINE_LINK.sub(lambda m: m[2], title)).visible)
        slug = re.sub(r"[^\w -]", "", text.casefold()).replace(" ", "-")
        unique = slug
        suffix = 1
        while unique in used:
            unique = f"{slug}-{suffix}"
            suffix += 1
        used.add(unique)
    return anchors | used


def check(root):
    def text(file):
        return file.read_text(encoding="utf-8")

    documents = {
        file: markdown_prose(text(file))
        for file in sorted(root.rglob("*"))
        if file.suffix.lower() == ".md" and file.is_file()
    }
    opening = opening_text(documents[root / "README.md"])
    problems = [f"README opening disclosure missing: {phrase}" for phrase in DISCLOSURES if phrase not in opening]
    for file, document in documents.items():
        for target in relative_targets(document):
            url = urlsplit(target)
            if url.scheme or url.netloc:
                continue
            destination = (file.parent / unquote(url.path)).resolve() if url.path else file
            if not destination.is_relative_to(root) or not destination.exists():
                problems.append(f"broken relative link: {file.relative_to(root)} -> {target}")
                continue
            if url.fragment and destination.suffix.lower() == ".md":
                if unquote(url.fragment).casefold() not in heading_anchors(documents[destination]):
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
        html_link = '<a href = "cycle-01.md#result">Cycle result</a>'
        harmless_example = '<a href="example-only.md">Example</a>'
        opening = (
            "# Notes\n\n" + " ".join(DISCLOSURES) + "\n\n[Cycle](cycle-01.md#result)\n\n"
            + html_link + "\n\n"
            + "[Named result](cycle-01.md#named)\n"
            + "[Parentheses](notes(draft).md)\n"
            + "\n~~~html\n" + harmless_example + "\n~~~\n"
            + "\nInline example: \x60" + harmless_example + "\x60.\n"
        )
        (root / "notes(draft).md").write_text("# Draft\n", encoding="utf-8")
        facts = "# Result\n\n<a id=\x27named\x27></a>\n\neight nonzero unit coefficients in each direction, disjoint supports, (2,2), (3,1), (1,3).\n\n~~~md\n# Example heading\n~~~\n"
        clean_script = "print(" + repr("\n".join(SCRIPT_OUTPUT[script.name])) + ")"
        fixtures = [
            *((readme, opening.replace(phrase, ""), "README opening disclosure missing") for phrase in DISCLOSURES),
            (readme, opening.replace("[Cycle](cycle-01.md", "[Cycle](missing.md"), "broken relative link"),
            (readme, opening.replace(DISCLOSURES[1], f"<!-- {DISCLOSURES[1]} -->"), "README opening disclosure missing"),
            (readme, opening.replace(DISCLOSURES[1], f"<span hidden>{DISCLOSURES[1]}</span>"), "README opening disclosure missing"),
            (readme, opening.replace(DISCLOSURES[1], f"<details>{DISCLOSURES[1]}</details>"), "README opening disclosure missing"),
            (readme, opening.replace(DISCLOSURES[1], f'[Visible](cycle-01.md "{DISCLOSURES[1]}")'), "README opening disclosure missing"),
            (readme, opening.replace(DISCLOSURES[1], f"![{DISCLOSURES[1]}](cycle-01.md)"), "README opening disclosure missing"),
            (readme, opening.replace("# Notes\n\n", f'# Notes\n\n[reference]: cycle-01.md "{DISCLOSURES[1]}"\n')
             .replace(" " + DISCLOSURES[1], ""), "README opening disclosure missing"),
            (readme, opening.replace(DISCLOSURES[1], "").replace(
                DISCLOSURES[2], f"{DISCLOSURES[2]}<p>{DISCLOSURES[1]}</p>"), "README opening disclosure missing"),
            (readme, opening.replace(html_link, '<a href = "missing-review-control-5c395a.md">Cycle result</a>'), "broken relative link"),
            (readme, opening.replace(html_link, "<a HREF\n=\nmissing.md>Cycle result</a>"), "broken relative link"),
            (readme, opening.replace(html_link, "<a href = 'cycle-01.md#absent'>Cycle result</a>"), "broken relative link"),
            (readme, opening.replace("[Cycle](cycle-01.md#result)", "[Cycle](cycle-01.md#example-heading)"), "broken relative link"),
            (readme, opening.replace("notes(draft).md", "absent(draft).md"), "broken relative link"),
            (readme, opening.replace("[Cycle](cycle-01.md#result)", "[Cycle](cycle-01.md#absent)"), "broken relative link"),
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
