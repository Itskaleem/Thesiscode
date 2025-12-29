# Dataset Utilities

This folder contains helper scripts and notebooks for recording, cleaning, and validating the dataset.

## Contents

- `webcame_recorder.py`: capture raw samples.
- `speed_test.py`: camera FPS sanity checks.
- `check_supported_Res.py`: validate camera resolutions.
- `clean_dlc.ipynb`: dataset cleanup notebook.
- `utils.py`: shared helpers for recording and image export.

## Notes

These scripts assume access to a webcam via OpenCV. Update `config.ini` or your environment as needed before running data collection.
