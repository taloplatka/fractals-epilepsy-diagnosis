# Fractals in Epilepsy Diagnosis

This repository contains the code used in the seminar paper "Fractals in Epilepsy Diagnosis", which explores how fractal dimensions can be used as features to classify ictal and interictal EEG signals.

## Data

To reproduce the experiments, users must downloads sets D and E from the Bonn EEG Dataset, raw EEG segments should be filtered between 0.5-40Hz. See scripts

## Overview

The project evaluates three algorithms:

- Higuchi
- Katz
- Modified Katz

Run on EEG recordings from the Bonn EEG Dataset, using windowed feature extraction and machine learning classifiers (KNN and SVM).

Due to licensing, the dataset itself is not included.

The experiments follow the pipeline described in the paper.

## Requirements

- Python 3.13
- NumPy
- SciPy
- scikit-learn
- matplotlib
