from datasets import load_dataset, DatasetDict
import os

# Define local path to save dataset
local_path = "./datasets"

# Check if local dataset exists
if os.path.exists(local_path):
    print("Loading dataset from local files...")
    swe_bench_dev = load_dataset("json", data_files={"dev": f"{local_path}/dev.json"})["dev"]
else:
    print("Downloading dataset from Hugging Face...")
    swe_bench_dev = load_dataset("SWE-bench/SWE-bench", split="dev")

    # Save to local files (as JSON for simplicity)
    os.makedirs(local_path, exist_ok=True)
    swe_bench_dev.to_json(f"{local_path}/dev.json")

