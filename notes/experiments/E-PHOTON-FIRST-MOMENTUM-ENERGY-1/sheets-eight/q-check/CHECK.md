# First-harmonic detector calibration

The fixture reads the pinned magnetic measuring routine at 8³×8. Across all six polarizations it compares the five native lag values to the known Fourier signal of a prescribed time-modulated magnetic dipole. Duplicating the dipole half a box away cancels the first harmonic and leaves a separately measured second harmonic. All three runs passed.

| Platform | Maximum absolute error over native lags | Smallest second-harmonic amplitude in the null test |
|---|---:|---:|
| macOS arm64 | 4.0 × 10⁻¹⁵ | 172.15961906 |
| Linux x86_64 | 3.99680289 × 10⁻¹⁵ | 172.15961906 |
| Linux aarch64 | 3.10862447 × 10⁻¹⁵ | 172.15961906 |

The Linux runners retrieved the source from commit d5310fc3bc7662df6040fea914727440036c6f4f and compiled independently with C++17 and GMP. The fixture checks that the measured implementation matches its fixed SHA-256. GCC issued internal-linkage warnings about the test translation unit. These are deterministic numerical checks of the detector, separate from statistical evidence for a vacuum spectral line.
