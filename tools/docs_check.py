#!/usr/bin/env python3
"""Traceability check for PathCaster docs, rule data, code and tests.

Rule: a document cites only the layers above it (cite upstream, never downstream).

    foundation (D, Q, A, Cn-Pnn, R, HY)  ->  PRD (F-, NF-, G-, O-)
        ->  TDD (TD-) / design (SC-)  ->  code and tests

Commands (run from anywhere in the repo, Python 3.9+, standard library only):

    python3 tools/docs_check.py check            # all checks; exit 1 on an error
    python3 tools/docs_check.py trace F-X1       # where an ID is defined and every place that cites it
    python3 tools/docs_check.py matrix [--tier Launch]   # feature traceability table (printed, not committed)

The rules and the ID table are in docs/README.md ("Traceability").
"""

from __future__ import annotations

import argparse
import os
import re
import signal
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Coverage gates (check 4). Turn each one on when its phase ends.
GATES = {
    "tdd": False,     # end of Phase 3: every Launch feature has a TDD "Implements:" line
    "design": False,  # end of Phase 4: every Launch feature is cited in docs/design/
    "tests": False,   # Phase 5: every reference case (R, HY) is cited in tests/
}

TEXT_SUFFIXES = {
    ".md", ".py", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs", ".json", ".yaml", ".yml",
    ".toml", ".sql", ".go", ".rs", ".java", ".kt", ".swift", ".rb", ".cs", ".txt",
}
SKIP_PREFIXES = ("tools/", ".github/", ".claude/")

# ---------------------------------------------------------------------------
# ID patterns. "(?<![\w-])" and "(?![\w])" stop partial matches (F-X1 in F-X10).
B = r"(?<![\w-])"
E = r"(?![\w])"
CITE = {
    "F": re.compile(B + r"(F-[A-Z]\d+)(?:\.((?:AC)?\d+))?" + E),
    "C": re.compile(B + r"(C\d-P\d\d)" + E),
    "R": re.compile(B + r"(R\d\d(?:-[a-z])?)" + E),
    "HY": re.compile(B + r"(HY\d(?:-[A-Za-z])?)" + E),
    "D": re.compile(B + r"(D\d{1,2})" + E),
    "Q": re.compile(B + r"(Q\d{1,2})" + E),
    "A": re.compile(B + r"(A\d{1,2})" + E),
    "NF": re.compile(B + r"(NF-\d+)" + E),
    "G": re.compile(B + r"(G-\d+)" + E),
    "O": re.compile(B + r"(O-\d+)" + E),
    "TD": re.compile(B + r"(TD-\d{3})" + E),
    "SC": re.compile(B + r"(SC-\d{2,3})" + E),
}
# Layer that owns each ID type, and the order of layers (upstream first).
OWNER = {"D": "foundation", "Q": "foundation", "A": "foundation", "C": "foundation",
         "R": "foundation", "HY": "foundation", "F": "prd", "NF": "prd", "G": "prd",
         "O": "prd", "TD": "tdd", "SC": "design"}
RANK = {"foundation": 0, "prd": 1, "tdd": 2, "design": 2, "rules": 2, "code": 3, "tests": 3}
DOWNSTREAM = {"tdd", "design", "code", "tests", "rules"}


def layer_of(path: str) -> str:
    if path.startswith("docs/foundation/"):
        return "foundation"
    if path.startswith("docs/prd/"):
        return "prd"
    if path.startswith("docs/tdd/"):
        return "tdd"
    if path.startswith("docs/design/"):
        return "design"
    if path.startswith("docs/archive/"):
        return "archive"
    if path.startswith("docs/"):
        return "index"          # docs/README.md, session_handoff.md and similar
    if path.startswith("rules/"):
        return "rules"
    if path.startswith("tests/") or "/tests/" in path or re.search(r"(^|/)test_[^/]*$|\.test\.|\.spec\.", path):
        return "tests"
    return "code"


def repo_files() -> list[str]:
    try:
        out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
        files = out.split()
    except (OSError, subprocess.CalledProcessError):
        files = [str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]
    return sorted(f for f in files
                  if Path(f).suffix in TEXT_SUFFIXES and not f.startswith(SKIP_PREFIXES)
                  and (ROOT / f).exists())


def read_lines(path: str) -> list[str]:
    return (ROOT / path).read_text(encoding="utf-8").splitlines()


# ---------------------------------------------------------------------------
class Repo:
    def __init__(self) -> None:
        self.files = repo_files()
        self.lines = {f: read_lines(f) for f in self.files}
        self.defs: dict[str, dict[str, list[tuple[str, int]]]] = defaultdict(lambda: defaultdict(list))
        self.features: dict[str, dict] = {}
        self.anchors: dict[str, list[tuple[str, int]]] = defaultdict(list)
        self.headings: dict[str, list[tuple[str, int]]] = defaultdict(list)
        self._collect_definitions()

    def _def(self, kind: str, ident: str, path: str, n: int) -> None:
        self.defs[kind][ident].append((path, n))

    def _scan(self, kind: str, glob: str, pattern: str) -> None:
        rx = re.compile(pattern)
        for f in self.files:
            if Path(f).match(glob) or f == glob:
                for n, line in enumerate(self.lines[f], 1):
                    m = rx.match(line)
                    if m:
                        self._def(kind, m.group(1), f, n)

    def _collect_definitions(self) -> None:
        feat_glob = "docs/prd/07_features/*.md"
        row = re.compile(r"^\| (F-[A-Z]\d+) \|(.*)\|\s*$")
        for f in self.files:
            if not Path(f).match(feat_glob):
                continue
            for n, line in enumerate(self.lines[f], 1):
                m = row.match(line)
                if m:
                    cols = [c.strip() for c in m.group(2).split("|")]
                    fid = m.group(1)
                    self._def("F", fid, f, n)
                    if len(cols) >= 7:
                        self.features.setdefault(fid, {"file": f, "line": n, "name": cols[0],
                                                       "tier": cols[1], "advice": cols[6]})
                m = re.match(r"^- (F-[A-Z]\d+\.(?:AC)?\d+)\b", line)
                if m:
                    self._def("Fsub", m.group(1), f, n)
                m = re.match(r'^<a id="(f-[a-z]\d+)"></a>', line)
                if m:
                    self.anchors[m.group(1).upper()].append((f, n))
                m = re.match(r"^### (F-[A-Z]\d+) ", line)
                if m:
                    self.headings[m.group(1)].append((f, n))
        self._scan("D", "docs/foundation/planning/decisions_and_hypotheses.md", r"^\| (D\d+) \|")
        self._scan("Q", "docs/foundation/planning/open_questions.md", r"^- \*\*(Q\d+)\.")
        self._scan("A", "docs/foundation/planning/calculation_reference_cases.md", r"^\| (A\d+) \|")
        self._scan("R", "docs/foundation/planning/calculation_reference_cases.md", r"^#{2,3} (R\d\d(?:-[a-z])?):")
        self._scan("R", "docs/foundation/planning/calculation_reference_cases.md", r"^\| (R\d\d-[a-z])\b")
        self._scan("HY", "docs/foundation/planning/calculation_reference_cases.md", r"^#{2,3} (HY\d(?:-[A-Za-z])?):")
        self._scan("C", "docs/foundation/research/categories/*.md", r"^\| (C\d-P\d\d) \|")
        self._scan("NF", "docs/prd/13_nonfunctional.md", r"^- (NF-\d+) ")
        self._scan("G", "docs/prd/14_release_open_items.md", r"^\| (G-\d+) ")
        self._scan("O", "docs/prd/14_release_open_items.md", r"^\| (O-\d+) \|")
        for f in self.files:
            m = re.match(r"^docs/tdd/adr/(TD-\d{3})-[^/]+\.md$", f)
            if m:
                self._def("TD", m.group(1), f, 1)
            m = re.match(r"^docs/design/screens/(SC-\d{2,3})[^/]*\.md$", f)
            if m:
                self._def("SC", m.group(1), f, 1)

    def exists(self, kind: str, ident: str, sub: str | None = None) -> bool:
        if kind == "F" and sub:
            return f"{ident}.{sub}" in self.defs["Fsub"]
        if kind == "R" and ident not in self.defs["R"] and "-" in ident:
            return False
        return ident in self.defs[kind]

    def citations(self):
        """Yield (path, line_no, line, kind, ident, sub) for every ID in every scanned file."""
        for f in self.files:
            for n, line in enumerate(self.lines[f], 1):
                for kind, rx in CITE.items():
                    for m in rx.finditer(line):
                        sub = m.group(2) if kind == "F" else None
                        yield f, n, line, kind, m.group(1), sub


# ---------------------------------------------------------------------------
def github_slugs(lines: list[str]) -> set[str]:
    slugs: set[str] = set()
    seen: dict[str, int] = {}
    fence = False
    for line in lines:
        if line.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        slugs.update(re.findall(r'<a id="([^"]+)"', line))
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            s = re.sub(r"[^\w\- ]", "", m.group(1).strip().lower()).replace(" ", "-")
            k = seen.get(s, 0)
            seen[s] = k + 1
            slugs.add(s if k == 0 else f"{s}-{k}")
    return slugs


def check(repo: Repo) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Every cited ID exists (archive is history and is skipped).
    for f, n, _line, kind, ident, sub in repo.citations():
        if layer_of(f) == "archive":
            continue
        if not repo.exists(kind, ident, sub):
            full = f"{ident}.{sub}" if sub else ident
            errors.append(f"{f}:{n}: unknown ID {full}")

    # 2. Feature definitions: one summary row, a valid tier, anchor and heading for Launch.
    for kind in ("F", "C", "D", "Q", "R", "HY", "NF", "G", "O", "A"):
        for ident, locs in repo.defs[kind].items():
            # One case may span consecutive table rows (for example R09-a has two rows).
            locs = [loc for i, loc in enumerate(locs)
                    if i == 0 or loc[0] != locs[i - 1][0] or loc[1] != locs[i - 1][1] + 1]
            if len(locs) > 1:
                where = ", ".join(f"{p}:{n}" for p, n in locs)
                errors.append(f"{ident} is defined {len(locs)} times: {where}")
    for fid, info in repo.features.items():
        if info["tier"] not in ("Launch", "Later", "Out"):
            errors.append(f"{info['file']}:{info['line']}: {fid} has tier '{info['tier']}'")
        if info["tier"] == "Launch":
            if len(repo.anchors.get(fid, [])) != 1:
                errors.append(f"{info['file']}: Launch feature {fid} needs exactly one <a id=\"{fid.lower()}\"></a>")
            if len(repo.headings.get(fid, [])) != 1:
                errors.append(f"{info['file']}: Launch feature {fid} needs exactly one '### {fid} ' heading")
    for fid, locs in repo.headings.items():
        if fid not in repo.features:
            errors.append(f"{locs[0][0]}:{locs[0][1]}: heading for {fid} has no summary row")
            continue
        tier = repo.features[fid]["tier"]
        if tier in ("Later", "Out"):
            # A delayed feature keeps its section with a tier line (docs/workflow.md).
            f, n = locs[0]
            after = [x for x in repo.lines[f][n:n + 4] if x.strip()]
            if not after or not after[0].startswith(f"**Tier: {tier}."):
                errors.append(f"{f}:{n}: {fid} is tier {tier} but its section has no '**Tier: {tier}.**' line")

    # 3. Downstream layers do not cite Out features; Later only where marked deferred.
    heading = {}
    for f, n, line, kind, ident, _sub in repo.citations():
        lay = layer_of(f)
        if kind == "F" and lay in DOWNSTREAM and ident in repo.features:
            tier = repo.features[ident]["tier"]
            if tier == "Out":
                errors.append(f"{f}:{n}: cites {ident}, which is tier Out")
            elif tier == "Later":
                if f not in heading:
                    heading[f] = {}
                    current = ""
                    for i, text in enumerate(repo.lines[f], 1):
                        if text.startswith("#"):
                            current = text
                        heading[f][i] = current
                ctx = (line + " " + heading[f].get(n, "")).lower()
                if "deferred" not in ctx:
                    errors.append(f"{f}:{n}: cites Later feature {ident} outside a section marked 'deferred'")
        # Direction warnings: a layer cites an ID owned by a layer below it.
        if lay in RANK and OWNER[kind] in RANK and RANK[OWNER[kind]] > RANK[lay]:
            warnings.append(f"{f}:{n}: {lay} cites {ident} ({OWNER[kind]}): cite upstream only")

    # 4. Coverage gates (off until their phase ends).
    launch = [fid for fid, i in repo.features.items() if i["tier"] == "Launch"]
    if GATES["tdd"] or GATES["design"] or GATES["tests"]:
        cited = defaultdict(set)
        for f, _n, line, kind, ident, _sub in repo.citations():
            lay = layer_of(f)
            if lay == "tdd" and "Implements:" in line and kind == "F":
                cited["tdd"].add(ident)
            if lay == "design" and kind == "F":
                cited["design"].add(ident)
            if lay == "tests" and kind in ("R", "HY"):
                cited["tests"].add(ident)
        if GATES["tdd"]:
            errors += [f"coverage: Launch feature {x} has no TDD 'Implements:' line" for x in launch if x not in cited["tdd"]]
        if GATES["design"]:
            errors += [f"coverage: Launch feature {x} is not cited in docs/design/" for x in launch if x not in cited["design"]]
        if GATES["tests"]:
            cases = list(repo.defs["R"]) + list(repo.defs["HY"])
            # A case with variants (R01 has R01-a ...) is covered by its variants.
            cases = [c for c in cases if not any(o.startswith(c + "-") for o in cases)]
            errors += [f"coverage: reference case {x} has no test" for x in cases if x not in cited["tests"]]

    # 5. The §12 flagged list matches the advice flags and tiers in §7.
    adv_file = "docs/prd/12_advice_boundary.md"
    if adv_file in repo.lines:
        listed = {}
        for n, line in enumerate(repo.lines[adv_file], 1):
            m = re.match(r"^\| \[(F-[A-Z]\d+)\]\([^)]*\)[^|]*\| (\w+) \|", line)
            if m:
                listed[m.group(1)] = (m.group(2), n)
        flagged = {fid for fid, i in repo.features.items() if "Yes" in i["advice"]}
        for fid in sorted(flagged - set(listed)):
            errors.append(f"{adv_file}: {fid} has Advice = Yes in §7 but is not in the §12.2 list")
        for fid in sorted(set(listed) - flagged):
            errors.append(f"{adv_file}:{listed[fid][1]}: {fid} is in the §12.2 list but has no advice flag in §7")
        for fid in sorted(set(listed) & flagged):
            if listed[fid][0] != repo.features[fid]["tier"]:
                errors.append(f"{adv_file}:{listed[fid][1]}: {fid} tier is {listed[fid][0]} here, "
                              f"{repo.features[fid]['tier']} in §7")

    # 6. Relative Markdown links and anchors resolve.
    slug_cache: dict[str, set[str]] = {}
    for f in repo.files:
        if not f.endswith(".md"):
            continue
        fence = False
        base = os.path.dirname(f)
        for n, line in enumerate(repo.lines[f], 1):
            if line.startswith("```"):
                fence = not fence
                continue
            if fence:
                continue
            for target in re.findall(r"\]\(([^)\s]+)\)", line):
                if re.match(r"^[a-z][a-z0-9+.-]*:", target):
                    continue
                path, _, frag = target.partition("#")
                dest = f if path == "" else os.path.normpath(os.path.join(base, path))
                if not (ROOT / dest).exists():
                    errors.append(f"{f}:{n}: broken link {target}")
                    continue
                if frag and dest.endswith(".md"):
                    if dest not in slug_cache:
                        slug_cache[dest] = github_slugs(repo.lines.get(dest) or read_lines(dest))
                    if frag not in slug_cache[dest]:
                        errors.append(f"{f}:{n}: broken anchor {target}")

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")
    counts = {k: len(v) for k, v in repo.defs.items() if k != "Fsub"}
    tiers = defaultdict(int)
    for i in repo.features.values():
        tiers[i["tier"]] += 1
    print(f"\nIDs defined: {counts}")
    print(f"Features: {len(repo.features)} ({', '.join(f'{k} {v}' for k, v in sorted(tiers.items()))})")
    print(f"Gates on: {[g for g, on in GATES.items() if on] or 'none'}")
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


# ---------------------------------------------------------------------------
def kind_of(ident: str) -> str:
    for kind, rx in CITE.items():
        m = rx.fullmatch(ident)
        if m:
            return kind
    sys.exit(f"Unknown ID format: {ident}")


def trace(repo: Repo, ident: str) -> int:
    kind = kind_of(ident)
    base, _, sub = ident.partition(".")
    print(f"# {ident}")
    defs = repo.defs["Fsub" if (kind == "F" and sub) else kind].get(ident, [])
    if not defs:
        print("Defined: NOT FOUND")
    for p, n in defs:
        print(f"Defined: {p}:{n}")
    if kind == "F" and base in repo.features:
        i = repo.features[base]
        print(f"Tier: {i['tier']}  Advice: {i['advice']}  Name: {i['name']}")
    rx = re.compile(B + re.escape(ident) + (r"(?![\w])" if sub or kind != "F" else r"(?![0-9])"))
    by_layer = defaultdict(list)
    for f in repo.files:
        for n, line in enumerate(repo.lines[f], 1):
            if rx.search(line) and (f, n) not in defs:
                by_layer[layer_of(f)].append(f"{f}:{n}: {line.strip()[:160]}")
    for lay in ("foundation", "prd", "tdd", "design", "rules", "code", "tests", "index", "archive"):
        if by_layer[lay]:
            print(f"\n## {lay} ({len(by_layer[lay])})")
            print("\n".join(by_layer[lay]))
    return 0 if defs else 1


def feature_sections(repo: Repo) -> dict[str, str]:
    """Text of each feature: its summary row plus its section (anchor to next anchor or ## heading)."""
    text = {fid: [] for fid in repo.features}
    for fid, i in repo.features.items():
        text[fid].append(repo.lines[i["file"]][i["line"] - 1])
    for fid, locs in repo.anchors.items():
        if fid not in text:
            continue
        f, n = locs[0]
        for line in repo.lines[f][n:]:
            if line.startswith("<a id=") or line.startswith("## "):
                break
            text[fid].append(line)
    return {k: "\n".join(v) for k, v in text.items()}


def matrix(repo: Repo, tier: str | None) -> int:
    sections = feature_sections(repo)
    down = defaultdict(lambda: defaultdict(set))
    for f, _n, _line, kind, ident, _sub in repo.citations():
        lay = layer_of(f)
        if kind == "F" and lay in ("tdd", "design", "code", "tests", "rules"):
            down[ident][lay].add(f)
    print("| Feature | Tier | Advice | Decisions | Parameters | Cases | TDD | Design | Code | Tests |")
    print("|---|---|---|---|---|---|---|---|---|---|")

    def key(fid: str):
        return (fid[2], int(fid[3:]))

    for fid in sorted(repo.features, key=key):
        i = repo.features[fid]
        if tier and i["tier"] != tier:
            continue
        s = sections[fid]
        ids = lambda k: ", ".join(sorted({m.group(1) for m in CITE[k].finditer(s)}))
        cases = ", ".join(x for x in (ids("R"), ids("HY")) if x)
        advice = "Yes" if "Yes" in i["advice"] else "No"
        print(f"| {fid} | {i['tier']} | {advice} | {ids('D')} | {ids('C')} | {cases} | "
              + " | ".join(str(len(down[fid][lay])) for lay in ("tdd", "design", "code", "tests")) + " |")
    return 0


def main() -> int:
    if hasattr(signal, "SIGPIPE"):
        signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # allow "| head"
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    sp.add_parser("check", help="run all checks")
    t = sp.add_parser("trace", help="show where an ID is defined and cited")
    t.add_argument("id")
    mx = sp.add_parser("matrix", help="print the feature traceability table")
    mx.add_argument("--tier", choices=["Launch", "Later", "Out"])
    args = ap.parse_args()
    repo = Repo()
    if args.cmd == "check":
        return check(repo)
    if args.cmd == "trace":
        return trace(repo, args.id)
    return matrix(repo, args.tier)


if __name__ == "__main__":
    sys.exit(main())
