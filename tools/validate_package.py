#!/usr/bin/env python3
"""Validate a story package folder against the CLAUDE.md spec (stdlib only).

A package folder must contain:
  package.json  - machine-readable spec fields (see examples/)
  script.md     - beat-sheet script with narration
  scenes.md     - scene-by-scene generation prompts
  metadata.md   - upload title/description/tags/pinned comment

Checks (CLAUDE.md section in brackets):
  - required files and package.json fields present
  - hook text present, <=6 words, hook within first 2s        [5.2]
  - duration 35-55s; word count within +/-10% of duration*2.5 [5.1]
  - scenes 8-16                                               [5.1]
  - original_story true, reused_footage false                 [0, 7]
  - fictional story not framed as true                        [0, 7]
  - altered-content disclosure flag true                      [0, 7, 8]
  - music licensed/documented flag true                       [6.6]
  - QC checklist present and all true                         [7]
  - credits estimate within per-video cap (110)               [2]

Usage: python3 tools/validate_package.py <package-dir> [more dirs...]
Exit code 0 = all PASS, 1 = any FAIL.
"""
import json
import os
import sys

REQUIRED_FILES = ["package.json", "script.md", "scenes.md", "metadata.md"]
REQUIRED_FIELDS = [
    "slug", "title", "format", "hook_text", "hook_seconds",
    "duration_seconds", "word_count", "scenes", "credits_estimate",
    "original_story", "reused_footage", "framed_as_true",
    "disclosure_altered_content", "music_licensed", "checklist",
]
CHECKLIST_KEYS = [
    "original_story", "no_reused_assets", "format_rotated",
    "not_template_clone", "no_real_person", "disclosure_set",
    "hook_in_first_2s", "payoff_shown", "character_consistent",
    "captions_synced", "audio_ok",
]
CREDIT_CAP = 110


def validate(pkg_dir):
    """Return list of error strings; empty means PASS."""
    errors = []
    for name in REQUIRED_FILES:
        path = os.path.join(pkg_dir, name)
        if not os.path.isfile(path):
            errors.append(f"missing required file: {name}")
        elif os.path.getsize(path) == 0:
            errors.append(f"empty file: {name}")
    if errors:
        return errors

    try:
        with open(os.path.join(pkg_dir, "package.json")) as f:
            pkg = json.load(f)
    except (json.JSONDecodeError, OSError) as e:
        return [f"package.json unreadable: {e}"]

    for field in REQUIRED_FIELDS:
        if field not in pkg:
            errors.append(f"package.json missing field: {field}")
    if errors:
        return errors

    hook_words = str(pkg["hook_text"]).split()
    if not hook_words:
        errors.append("hook_text is empty [CLAUDE.md 5.2]")
    elif len(hook_words) > 6:
        errors.append(f"hook_text is {len(hook_words)} words, max 6 [5.2]: {pkg['hook_text']!r}")
    if not (0 < pkg["hook_seconds"] <= 2):
        errors.append(f"hook_seconds={pkg['hook_seconds']}, must be within first 2s [5.2]")

    dur = pkg["duration_seconds"]
    if not (35 <= dur <= 55):
        errors.append(f"duration_seconds={dur}, must be 35-55 [5.1]")
    expected_words = dur * 2.5
    if abs(pkg["word_count"] - expected_words) > 0.10 * expected_words:
        errors.append(
            f"word_count={pkg['word_count']} vs expected ~{expected_words:.0f} "
            f"(duration x 2.5 words/sec, +/-10%) [5.1]")

    if not (8 <= pkg["scenes"] <= 16):
        errors.append(f"scenes={pkg['scenes']}, must be 8-16 [5.1]")
    if pkg["credits_estimate"] > CREDIT_CAP:
        errors.append(f"credits_estimate={pkg['credits_estimate']} exceeds per-video "
                      f"cap {CREDIT_CAP} [2]")

    if pkg["original_story"] is not True:
        errors.append("original_story must be true [0]")
    if pkg["reused_footage"] is not False:
        errors.append("reused_footage must be false [0]")
    if pkg["framed_as_true"] is not False:
        errors.append("framed_as_true must be false: fiction is presented as fiction [0]")
    if pkg["disclosure_altered_content"] is not True:
        errors.append("disclosure_altered_content must be true [0]")
    if pkg["music_licensed"] is not True:
        errors.append("music_licensed must be true and documented in metadata.md [6.6]")

    checklist = pkg["checklist"]
    if not isinstance(checklist, dict):
        errors.append("checklist must be an object [7]")
    else:
        for key in CHECKLIST_KEYS:
            if checklist.get(key) is not True:
                errors.append(f"checklist.{key} is not true [7]")

    with open(os.path.join(pkg_dir, "metadata.md")) as f:
        meta = f.read().lower()
    if "ai-generated" not in meta and "ai generated" not in meta:
        errors.append("metadata.md must state visuals are AI-generated [8.1]")

    return errors


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if argv else 2
    failed = False
    for pkg_dir in argv:
        errors = validate(pkg_dir)
        if errors:
            failed = True
            print(f"FAIL {pkg_dir}")
            for e in errors:
                print(f"  - {e}")
        else:
            print(f"PASS {pkg_dir}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
