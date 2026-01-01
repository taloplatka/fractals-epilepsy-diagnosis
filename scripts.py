# # import numpy as np
# # import glob

# # from filter import bandpass_filter_bonn_eeg

# # # A_paths = sorted(glob.glob("Z/Z*.txt"))
# # # E_paths = sorted(glob.glob("S/S*.txt"))

# # # A_raw = np.vstack([np.loadtxt(p) for p in A_paths])
# # # E_raw = np.vstack([np.loadtxt(p) for p in E_paths])

# # # A_filtered = np.vstack([bandpass_filter_bonn_eeg(eeg, 0.5, 40) for eeg in A_raw])

# # # E_filtered = np.vstack([bandpass_filter_bonn_eeg(eeg, 0.5, 40) for eeg in E_raw])

# # # np.savez("A_filtered.npz", A=A_filtered)
# # # np.savez("E_filtered.npz", E=E_filtered)
# import numpy as np
# import glob
# from filter import bandpass_filter_bonn_eeg

# D_paths = sorted(glob.glob("F/F*.txt"))
# D_raw = np.vstack([np.loadtxt(p) for p in D_paths])
# D_filtered = np.vstack([bandpass_filter_bonn_eeg(eeg, 0.5, 40) for eeg in D_raw])
# np.savez("D_filtered.npz", D=D_filtered)

# from filter import bandpass_filter_bonn_eeg
# import numpy as np
# import matplotlib.pyplot as plt

# raw = np.loadtxt("S/S001.txt")
# filtered = bandpass_filter_bonn_eeg(raw, 0.5, 40)

# sampling_rate = 173.61
# duration_sec = 5
# n_samples = int(duration_sec * sampling_rate)

# time = np.arange(n_samples) / sampling_rate

# ylim = max(np.max(np.abs(raw[:n_samples])), np.max(np.abs(filtered[:n_samples])))

# plt.figure(figsize=(12, 4))

# plt.subplot(2, 1, 1)
# plt.plot(time, raw[:n_samples])
# plt.title("Raw EEG Signal")
# plt.ylabel("Amplitude (μV)")
# plt.ylim(-ylim, ylim)
# plt.grid(True)

# plt.subplot(2, 1, 2)
# plt.plot(time, filtered[:n_samples])
# plt.title("Filtered EEG Signal (0.5–40 Hz)")
# plt.xlabel("Time (seconds)")
# plt.ylabel("Amplitude (μV)")
# plt.ylim(-ylim, ylim)
# plt.grid(True)

# plt.tight_layout()
# plt.show()
