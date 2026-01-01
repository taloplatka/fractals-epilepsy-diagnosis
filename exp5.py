import numpy as np

from loader import load_D_filtered, load_E_filtered
from helpers import run_knn_with_results, extract_fd_features
from scipy.stats import wilcoxon


D_filtered = load_D_filtered()
E_filtered = load_E_filtered()

D_kfd = []
D_mkfd = []
E_kfd = []
E_mkfd = []

for eeg in D_filtered:
    results = extract_fd_features(
        eeg, want_higuchi=False, want_katz=True, want_mod_katz=True, want_means=True
    )
    D_kfd.append(results["katz_mean"])
    D_mkfd.append(results["modified_katz_mean"])

for eeg in E_filtered:
    results = extract_fd_features(
        eeg, want_higuchi=False, want_katz=True, want_mod_katz=True, want_means=True
    )
    E_kfd.append(results["katz_mean"])
    E_mkfd.append(results["modified_katz_mean"])

D_kfd = np.array(D_kfd)
E_kfd = np.array(E_kfd)
D_mkfd = np.array(D_mkfd)
E_mkfd = np.array(E_mkfd)

# Run with katz

katz_accs = []
katz_sens = []
katz_spes = []

X = np.concatenate([D_kfd, E_kfd])
X = X.reshape(-1, 1)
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

# Run with modified katz

accs = []
mkatz_sens = []
mkatz_spes = []

X = np.concatenate([D_mkfd, E_mkfd])
X = X.reshape(-1, 1)
y = np.array([0] * 100 + [1] * 100)

for seed in range(25):
    acc, sen, spe = run_knn_with_results(X, y, seed)
    accs.append(acc)
    mkatz_sens.append(sen)
    mkatz_spes.append(spe)

print("\nMKatz mean accuracy: ", np.mean(accs))
print("MKatz mean sensitivity: ", np.mean(mkatz_sens))
print("MKatz mean specificity: ", np.mean(mkatz_spes))

print("MKatz std accuracy: ", np.std(accs))
print("MKatz std sensitivity: ", np.std(mkatz_sens))
print("MKatz std specificity: ", np.std(mkatz_spes))

stat, p_value = wilcoxon(mkatz_sens, katz_sens, alternative="two-sided")
print(p_value)
stat, p_value = wilcoxon(mkatz_spes, katz_spes, alternative="two-sided")
print(p_value)
