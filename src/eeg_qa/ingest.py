import logging
import mne
from mne.datasets import eegbci
from mne_bids import BIDSPath, write_raw_bids

from eeg_qa.config import (
    BIDS_DATA_DIR,
    POWER_LINE_FREQ,
    RAW_DATA_DIR,
    RUN_TO_BIDS,
    SUBJECTS_DEV,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)
logger = logging.getLogger(__name__)


def download_and_convert_to_bids(subjects: list[int]) -> None:
    """Download PhysioNet EEGBCI EDF+ recordings and convert them to BIDS format."""
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    BIDS_DATA_DIR.mkdir(parents=True, exist_ok=True)
    runs = list(RUN_TO_BIDS.keys())

    for subject in subjects:
        logger.info(f"Processing subject S{subject:03d} (runs: {runs})...")
        edf_paths = eegbci.load_data(
            subjects=subject,
            runs=runs,
            path=str(RAW_DATA_DIR),
            update_path=False,
            verbose=False,
        )

        for run_id, edf_path in zip(runs, edf_paths):
            # preload=False is recommended by mne-bids during conversion
            raw = mne.io.read_raw_edf(edf_path, preload=False, verbose=False)

            # Standardize channel names (e.g., 'Fc5.' -> 'FC5') and apply 10-20 montage
            eegbci.standardize(raw)
            montage = mne.channels.make_standard_montage("standard_1020")
            raw.set_montage(montage, on_missing="ignore")
            raw.info["line_freq"] = POWER_LINE_FREQ

            bids_meta = RUN_TO_BIDS[run_id]
            bids_path = BIDSPath(
                subject=f"{subject:03d}",
                task=bids_meta["task"],
                run=bids_meta["run"],
                datatype="eeg",
                root=BIDS_DATA_DIR,
            )

            write_raw_bids(
                raw=raw,
                bids_path=bids_path,
                overwrite=True,
                verbose=False,
            )

    logger.info(f"BIDS ingestion completed at: {BIDS_DATA_DIR}")


if __name__ == "__main__":
    download_and_convert_to_bids(SUBJECTS_DEV)