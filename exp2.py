# This experiment examiens examines Higuchi vs Katz stats where the feature vector is the 10D vector
# of all FDs of windows

import numpy as np
from loader import load_D_filtered, load_E_filtered
from helpers import run_knn_with_results, extract_fd_features
from scipy.stats import wilcoxon

D_filtered = load_D_filtered()
E_filtered = load_E_filtered()

D_hfd = []
D_kfd = []
E_hfd = []
E_kfd = []


for eeg in D_filtered:
    results = extract_fd_features(
        eeg, want_higuchi=True, want_katz=True, want_means=True, want_vectors=True
    )
    D_hfd.append(results["higuchi_vector"])
    D_kfd.append(results["katz_vector"])

for eeg in E_filtered:
    results = extract_fd_features(
        eeg, want_higuchi=True, want_katz=True, want_means=True, want_vectors=True
    )
    E_hfd.append(results["higuchi_vector"])
    E_kfd.append(results["katz_vector"])

D_hfd = np.array(D_hfd)
D_kfd = np.array(D_kfd)
E_hfd = np.array(E_hfd)
E_kfd = np.array(E_kfd)


print(D_hfd[0], E_hfd[0], D_kfd[0], E_kfd[0])

# Higuchi

X = np.vstack([D_hfd, E_hfd])
y = np.array([0] * 100 + [1] * 100)

higuchi_accs = []
higuchi_sens = []
higuchi_spes = []
train_accs = []

for seed in range(25):
    acc, sen, spe = run_knn_with_results(X, y, seed)
    higuchi_accs.append(acc)
    higuchi_sens.append(sen)
    higuchi_spes.append(spe)

print("Higuchi mean accuracy:", np.mean(higuchi_accs))
print("Higuchi mean sensitivity: ", np.mean(higuchi_sens))
print("Higuchi mean specificity: ", np.mean(higuchi_spes))

print("Higuchi std accuracy:", np.std(higuchi_accs))
print("Higuchi std sensitivity: ", np.std(higuchi_sens))
print("Higuchi std specificity: ", np.std(higuchi_spes))


# # Katz Experiment

katz_accs = []
katz_sens = []
katz_spes = []

X = np.vstack([D_kfd, E_kfd])
y = np.array([0] * 100 + [1] * 100)

for seed in range(25):
    acc, sen, spe = run_knn_with_results(X, y, seed)
    katz_accs.append(acc)
    katz_sens.append(sen)
    katz_spes.append(spe)

print("\nKatz mean accuracy: ", np.mean(katz_accs))
print("Katz mean sensitivity: ", np.mean(katz_sens))
print("Katz mean specificity: ", np.mean(katz_spes))

print("Katz std accuracy: ", np.std(katz_accs))
print("Katz std sensitivity: ", np.std(katz_sens))
print("Katz std specificity: ", np.std(katz_spes))

stat, p_value = wilcoxon(katz_sens, higuchi_sens, alternative="greater")
print(p_value < 0.05)
