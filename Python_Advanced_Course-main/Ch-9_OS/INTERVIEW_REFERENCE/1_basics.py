"""Find data files newer than a date in the sibling Data directory."""
import os

# ================================================================
# INLINE EXPLANATION — OS paths and directory filtering
# ================================================================
# __file__ is the current source path.
# os.path.abspath makes it absolute; os.path.dirname extracts its folder.
# os.listdir finds names, while os.path.isfile confirms an entry is a file.

last_load = "2026-01-14"
data_directory = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Data")

for filename in os.listdir(data_directory):
    full_path = os.path.join(data_directory, filename)
    if os.path.isfile(full_path) and filename.split(".")[0] > last_load:
        print(f"Processing {filename} new file")
