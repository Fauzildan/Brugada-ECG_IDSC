from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent

# Dataset paths
DATA_RAW = ROOT_DIR / "Dataset" / "Raw"
DATA_FILES = ROOT_DIR / "Dataset" / "files"
DATA_PROCESSED = ROOT_DIR / "Dataset" / "Pre-Processed"

# Notebook output path
OUTPUTS_DIR = ROOT_DIR / "Outputs"