
from pathlib import Path
from collections import Counter
import soundfile as sf

# CHANGE THESE TWO PATHS
protocol_file = Path(r"C:\Fakefinder_Transfer\data\raw\audio\ASVspoof2019_LA\ASVspoof2019_LA_cm_protocols\ASVspoof2019.LA.cm.eval.trl.txt")

audio_folder = Path(r"C:\Fakefinder_Transfer\data\raw\audio\ASVspoof2019_LA\ASVspoof2019_LA_eval\flac")

# Read protocol
rows = [
    line.split()
    for line in protocol_file.read_text().splitlines()
    if line.strip()
]

file_ids = [row[1] for row in rows]

total = len(file_ids)

# Find duplicate protocol entries
counts = Counter(file_ids)
duplicates = sum(count - 1 for count in counts.values() if count > 1)

# Check missing and unreadable files
missing = 0
unreadable = 0

for file_id in counts:
    matches = list(audio_folder.rglob(file_id + ".flac"))

    if not matches:
        missing += 1
        continue

    try:
        info = sf.info(str(matches[0]))
    except Exception:
        unreadable += 1

# Valid unique records
cleaned = len(counts) - missing - unreadable

print("\n===== DATASET QUALITY REPORT =====")
print("Total audio evaluation records:", total)
print("Missing files:", missing)
print("Unreadable files:", unreadable)
print("Missing or unreadable files:", missing + unreadable)
print("Duplicate records:", duplicates)
print("Records after cleaning:", cleaned)
