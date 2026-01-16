import os

CHECKLIST_FILE = "smoke_checklist_v1.md"
REQUIRED_HEADER = "# Registration Page Smoke Test"

if not os.path.exists(CHECKLIST_FILE):
    print("Checklist file not found.")
    exit(1)

with open(CHECKLIST_FILE, "r", encoding="utf-8") as file:
    lines = file.readlines()

if lines and lines[0].strip() == REQUIRED_HEADER:
    print("Checklist header found.")
else:
    print("Required checklist header missing.")
