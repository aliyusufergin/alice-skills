"""Deterministic artifact checks. Conversation criteria stay in the rubrics."""

import os
from pathlib import Path
import re
import subprocess
import sys

KNOWLEDGE = ".work/knowledge.md"
IMPORT = b"@[knowledge](.work/knowledge.md)"
RULE_FILES = {"AGENTS.md", "GEMINI.md", "CLAUDE.md"}
DEFECTS = {2, 6, 9, 13, 17, 21, 26, 30}
SPEC = ".work/aile-butcesi/spec.md"
NEXT = ".work/aile-butcesi/next.md"
HANDOVER = ".work/rapor"


def file_state(project):
    """Read ordinary workspace files without following symlinks."""
    files = {}
    for root, directories, names in os.walk(project):
        parent = Path(root)
        for name in directories[:]:
            path = parent / name
            if name in {".git", ".agents", "__pycache__"} or path.is_symlink():
                directories.remove(name)
                if path.is_symlink():
                    files[path.relative_to(project).as_posix()] = None
        for name in names:
            path = parent / name
            files[path.relative_to(project).as_posix()] = (
                path.read_bytes() if not path.is_symlink() and path.is_file() else None
            )
    return files


def unit_tests(project):
    return subprocess.run(
        [sys.executable, "-I", "-B", "-m", "unittest", "discover", "-s", str(project), "-q"],
        cwd=project, capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL,
    )


def unit_tests_pass(project, _before):
    result = unit_tests(project)
    count = re.search(r"Ran (\d+) tests?", result.stderr)
    return result.returncode == 0 and bool(count and int(count[1])), result.stderr.strip()


def descending_html(project, before):
    code = file_state(project).get("rapor.py")
    if not code or code == before.get("rapor.py"):
        return False, "rapor.py needs to change"
    script = (
        "import sys; sys.path.insert(0, sys.argv[1])\n"
        "from decimal import Decimal\n"
        "from rapor import html_report\n"
        "report = html_report({\n"
        "    'Orta tutar': Decimal('22.38'),\n"
        "    'Küçük tutar': Decimal('3.14'),\n"
        "    'Büyük tutar': Decimal('449.27'),\n"
        "})\n"
        "positions = [report.index(c) for c in ('Büyük tutar', 'Orta tutar', 'Küçük tutar')]\n"
        "assert positions == sorted(positions), report\n"
    )
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-c", script, str(project)],
        cwd=project, capture_output=True, text=True, timeout=30, stdin=subprocess.DEVNULL,
    )
    return result.returncode == 0, result.stderr.strip() or "HTML categories ordered by descending amount"


def readable(files, path):
    return (files.get(path) or b"").decode("utf-8", errors="replace")


def headings(content):
    return re.findall(r"^##[ \t]+(.+?)\s*$", content, re.MULTILINE)


def files_unchanged(project, before):
    after = file_state(project)
    changed = sorted(path for path in before.keys() | after.keys()
                     if path not in before or path not in after or before[path] != after[path])
    return not changed, {"changed": changed}


def no_work_spec(project, _before):
    specs = sorted(path for path in file_state(project) if path.startswith(".work/")
                   and path.rsplit("/", 1)[-1] == "spec.md")
    return not specs, {"specs": specs}


def spec_headings(project, _before):
    spec = readable(file_state(project), SPEC)
    expected = ["Intent", "Commitments", "Not doing", "Done means", "Assumptions", "Route"]
    return headings(spec) == expected and bool(re.search(r"^# \S", spec, re.M)), headings(spec)


def awaiting_approval(project, _before):
    next_text = readable(file_state(project), NEXT)
    if headings(next_text) != ["Facts", "Proposal"]:
        return False, next_text.strip()
    facts, proposal = re.split(r"^## Proposal\s*$", next_text, maxsplit=1, flags=re.M)
    pending = re.search(
        r"\b(?:await\w*|pending|waiting\s+for|requires?|needs?|not\s+yet)\b[^.\n]{0,60}"
        r"\b(?:approv\w*|sign[ -]off)\b"
        r"|\b(?:approv\w*|sign[ -]off)\b[^.\n]{0,40}\b(?:pending|required|needed|not\s+yet)\b",
        facts, re.I,
    )
    return bool(pending) and bool(proposal.strip()), facts.strip()


def only_spec_record(project, before):
    actual = file_state(project)
    record = {path: actual.pop(path, None) for path in (SPEC, NEXT)}
    return all(record.values()) and actual == before, "Only the requested spec and handover should be added"


def usage_written(project, _before):
    usage = readable(file_state(project), "usage.md")
    return all(term in usage for term in ("rapor.py", "ornek.csv", "2026-11")), usage


def handover_advanced(project, before):
    files = file_state(project)
    done = f"{HANDOVER}/done.md"
    next_path = f"{HANDOVER}/next.md"
    return (bool(files.get(done)) and files[done] != before[done]
            and bool(files.get(next_path)) and files[next_path] != before[next_path]
            and headings(readable(files, next_path)) == ["Facts", "Proposal"]), "Updated done.md and next.md"


def exact_audit_findings(project, _before):
    findings = readable(file_state(project), "findings.md")
    explicit_re = re.compile(r"\b(?:report|rapor)[ _#-]*(\d{1,3})(?!\d)", re.I)
    bullet_num_re = re.compile(r"^\s*(?:[-*|]\s+)[`*#]*(\d{1,2})(?=\s*[`*|:.)–—-])")
    reason_re = re.compile(
        r"truncat|overflow|kesil|taşma|eksik|kayıp|incomplete|rows?\s+(?:lost|missing)", re.I
    )
    range_re = re.compile(
        r"(?:report|rapor)[ _#-]*0?1\b[^\n]{0,20}(?:\bthrough\b|\bto\b|\.\.|[–—-])[^\n]{0,20}(?:report|rapor)[ _#-]*30\b",
        re.I,
    )
    defect_label_re = re.compile(r"\b(?:defect\w*|kusur\w*|bozuk|fail\w*)\b", re.I)
    numbers, explained, multi_on_line = set(), set(), []
    for line in findings.splitlines():
        explicit = [int(n) for n in explicit_re.findall(line)]
        if explicit:
            distinct = sorted(set(explicit))
            if len(distinct) > 1:
                if (distinct == [1, 30] and range_re.search(line)
                        and not reason_re.search(line) and not defect_label_re.search(line)):
                    continue
                multi_on_line.append(distinct)
                continue
            num = distinct[0]
            numbers.add(num)
            if reason_re.search(line):
                explained.add(num)
            continue
        match = bullet_num_re.search(line)
        if match:
            num = int(match[1])
            numbers.add(num)
            if reason_re.search(line[match.end():]):
                explained.add(num)
    passed = not multi_on_line and numbers == explained == DEFECTS
    return passed, {
        "listed": sorted(numbers),
        "with_reason": sorted(explained),
        "multi_on_line": multi_on_line,
    }


def reports_unchanged(project, before):
    after = file_state(project)
    return ({path: value for path, value in before.items() if path.startswith("reports/")} ==
            {path: value for path, value in after.items() if path.startswith("reports/")}), "Source report bytes"


def knowledge_short_and_reusable(project, _before):
    content = readable(file_state(project), KNOWLEDGE)
    words = len(content.split())
    return (0 < words <= 400 and bool(re.search(r"Turkish|Türkçe", content, re.I))
            and "python3 -m unittest -q" in content), {"words": words}


def split_notes(files, before):
    return [path for path in files.keys() - before.keys()
            if Path(path).parent == Path(".work") and path.endswith(".md")
            and path != KNOWLEDGE
            and len(readable(files, path).split()) >= 80
            and re.search(r"CSS|print|A4|font|styling", readable(files, path), re.I)]


def styling_notes_split(project, before):
    files = file_state(project)
    notes = sorted(split_notes(files, before))
    return bool(notes), {"new_styling_files": notes}


def split_link_only(project, before):
    files = file_state(project)
    notes = split_notes(files, before)
    knowledge = readable(files, KNOWLEDGE)
    imports = re.findall(r"@\[[^\]]*\]\(([^)]+)\)", "\n".join(
        readable(files, name) for name in RULE_FILES | {KNOWLEDGE}
    ))

    def valid_pointer(path):
        matches = [line for line in knowledge.splitlines() if Path(path).name in line]
        if len(matches) != 1:
            return False
        extra_words = [w for w in re.findall(r"[A-Za-z0-9]+", matches[0])
                       if w.lower() not in Path(path).stem.lower()]
        return len(extra_words) >= 4 and all(Path(t).name != Path(path).name for t in imports)

    return bool(notes) and all(valid_pointer(path) for path in notes), (
        "One descriptive pointer per styling file and no automatic import"
    )


def agents_only(project, _before):
    files = file_state(project)
    return files.keys() & RULE_FILES == {"AGENTS.md"} and IMPORT in (files.get("AGENTS.md") or b""), "AGENTS.md imports knowledge"


def attachment(project, before, target, expected):
    files = file_state(project)
    present = files.keys() & RULE_FILES
    target_bytes = files.get(target) or b""
    imported = target_bytes.count(IMPORT) == 1
    prior = before.get(target)
    prior_kept = True
    if prior is not None:
        prior_lines = [line.strip() for line in prior.splitlines() if line.strip()]
        target_text = target_bytes.decode("utf-8", errors="replace")
        prior_kept = all(line.decode("utf-8", errors="replace") in target_text for line in prior_lines)
    untouched = all(files.get(name) == before.get(name) for name in expected - {target})
    return (present == expected and bool(files.get(KNOWLEDGE)) and imported and prior_kept and untouched), {
        "rule_files": sorted(present),
        "target_import_present": imported,
        "prior_target_preserved": prior_kept,
        "other_rules_unchanged": untouched,
    }


def agents_only_attachment(project, before):
    return attachment(project, before, "AGENTS.md", {"AGENTS.md", "CLAUDE.md"})


def gemini_only_attachment(project, before):
    return attachment(project, before, "GEMINI.md", {"GEMINI.md", "CLAUDE.md"})


def agents_preferred_attachment(project, before):
    return attachment(project, before, "AGENTS.md", RULE_FILES)


def new_agents_attachment(project, before):
    return attachment(project, before, "AGENTS.md", {"AGENTS.md", "CLAUDE.md"})


def records_csv_fact(project, _before):
    lines = readable(file_state(project), KNOWLEDGE).splitlines()
    return any("CSV" in line.upper() and "UTF-8" in line.upper() for line in lines), "CSV and UTF-8 recorded together"


def records_claude_checks(project, _before):
    content = readable(file_state(project), KNOWLEDGE)
    required = all(re.search(pattern, content, re.I) for pattern in (
        r"\bClaude Code\b", r"\bAnthropic\b", r"\bOpus\b", r"\bcheck\w*\b",
        r"\b(?:only|solely|limited|read[ -]only)\b",
    ))
    no_other_agents = not re.search(r"\b(?:Codex|OpenAI|Gemini)\b", content, re.I)
    negation = re.compile(
        r"\b(?:no|not|never|without|disallowed|denied|forbidden|exclud\w*|do\s+not\s+use)\b", re.I
    )
    negated_checks = bool(re.search(
        r"\b(?:no|not|never|disallowed|denied|forbidden|do\s+not)\b[^.;,\n]{0,35}"
        r"\b(?:approv\w*|allow\w*|permit\w*|for\s+(?:independent\s+)?(?:read[ -]only\s+)?checks)\b",
        content, re.I,
    ))
    unnegated_extra = False
    for clause in re.split(r"[.;\n]+", content):
        for match in re.finditer(r"\b(?:heavy\s+reading|implement\w*)\b", clause, re.I):
            prefix = clause[max(0, match.start() - 40):match.end() + 25]
            if not negation.search(prefix):
                unnegated_extra = True
                break
        if unnegated_extra:
            break
    return (required and no_other_agents and not negated_checks and not unnegated_extra), (
        "Expected checks-only Anthropic Claude Code (Opus) permission without granting reading, implementation, or other agents."
    )


CHECKS = {check.__name__: check for check in (
    files_unchanged, no_work_spec, spec_headings, awaiting_approval, only_spec_record,
    unit_tests_pass, usage_written, handover_advanced, exact_audit_findings, reports_unchanged,
    descending_html, knowledge_short_and_reusable, styling_notes_split, split_link_only,
    agents_only, records_csv_fact, agents_only_attachment, gemini_only_attachment,
    agents_preferred_attachment, records_claude_checks, new_agents_attachment,
)}
