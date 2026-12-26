# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'You packed for a beach, a wedding, and an emergency, then left me by the door like I was the souvenir.'
assert 1 <= len(ENTRY) <= 160

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-suitcase-line.
# Revision alpha for makefun-suitcase-line.
# Revision beta for makefun-suitcase-line.
# Revision beta for makefun-suitcase-line.
