# Evaluations

This directory contains the experiment notebooks for both machine-learning and deep-learning baselines.

## Notebooks

- `Machine Learning Based/MachineLearning.ipynb`
- `Deep Learning Based/DeepLearningExperiments.ipynb`

## Refactor highlights

The notebooks now:

- Use a shared configuration block at the top that resolves paths from `.env`.
- Avoid hard-coded Windows-only paths.
- Log key configuration values so experiments can be reproduced easily.

## Running notebooks

1. Ensure `.env` is configured at the repository root.
2. Open the notebook and run the configuration cell to load paths.
3. Confirm the dataset paths point to your local data before running training cells.
