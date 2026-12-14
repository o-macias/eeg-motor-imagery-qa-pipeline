from pathlib import Path

# Project directory paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
BIDS_DATA_DIR = PROJECT_ROOT / "data" / "interim" / "bids"
PROCESSED_DATA_DIR = PROJECT_ROOT / "data" / "processed"
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"

# PhysioNet EEGBCI (eegmmidb v1.0.0) dataset parameters
EXPECTED_SFREQ = 160.0  # Hz
POWER_LINE_FREQ = 60.0  # Hz (recorded in the US at Wadsworth Center)

# Start with 3 subjects for fast iteration; scale to 1..15 in Milestone 4
SUBJECTS_DEV = [1, 2, 3]
SUBJECTS_FULL = list(range(1, 16))

# Map PhysioNet runs to valid BIDS alphanumeric task/run labels
RUN_TO_BIDS = {
    1: {"task": "restEO", "run": "01"},        # Baseline: eyes open (1 min)
    2: {"task": "restEC", "run": "01"},        # Baseline: eyes closed (1 min)
    4: {"task": "motorImagery", "run": "01"},  # Motor imagery: left/right fist (2 min)
    8: {"task": "motorImagery", "run": "02"},  # Repetition 2
    12: {"task": "motorImagery", "run": "03"}, # Repetition 3
}