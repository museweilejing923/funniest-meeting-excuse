"""Funniest excuse for skipping a meeting: the houseplant has receipts."""
import os, sys
ENTRY = "I have to skip the meeting; my houseplant called an emergency session about my life choices, and it brought receipts."
MAX_LEN = 140
REQUIRED_PHRASES = ("skip the meeting", "houseplant")
def refuse(why):
    print(f"rejected: {why}", file=sys.stderr)
    raise SystemExit(1)
def require_text(line):
    if line.strip() == "": refuse("excuse is empty")
    if len(line) > MAX_LEN: refuse(f"excuse is over {MAX_LEN} characters")
    if "\n" in line or any(ord(c) < 32 for c in line): refuse("excuse must be one clean line")
    if "  " in line: refuse("excuse must keep even spacing")
def require_meeting(line):
    for phrase in REQUIRED_PHRASES:
        if phrase not in line: refuse(f"excuse must keep the phrase {phrase}")
def require_punchline(line):
    if "receipts" not in line: refuse("excuse must end on the receipts")
    if not line.endswith("receipts."): refuse("excuse must close with 'receipts.'")
def check_entry(line):
    require_text(line); require_meeting(line); require_punchline(line)
def output_file():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")
def save(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
def reread(path):
    with open(path, "rb") as fh:
        return fh.read()
def main():
    check_entry(ENTRY)
    path = output_file()
    save(path)
    if reread(path) != (ENTRY + "\n").encode("utf-8"):
        refuse("saved output differs from entry")
if __name__ == "__main__":
    main()
