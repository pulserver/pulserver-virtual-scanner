# Fourier signal model

```{admonition} TL;DR
:class: tldr

- The engine calculates magnetization from executed RF pulses, gradient moments and tissue properties using Bloch pulse profiles and extended phase graphs.
- A compressed temporal basis and Fourier transforms encode that magnetization into complex multichannel raw data.
- Tissue sampling, RF approximations and the treatment of coherence pathways limit the accuracy; use numerical and experimental validation appropriate to the sequence.
```

## Digital subject

A phantom specifies equilibrium magnetization, relaxation times ($T_1$, $T_2$ and $T_2'$), chemical shift and off-resonance. Analytic ellipses are convenient for controlled experiments; BrainWeb provides a three-dimensional anatomical subject with tissue fractions and susceptibility-induced field variations. The subject can be sampled at a resolution independent of the reconstructed voxel size.

The transmitter and receiver coils are fixed in the physical scanner frame. The transmit field alters RF excitation and the receive sensitivities weight the MR signal. Analytic coil configurations approximate spatially varying fields; electromagnetic simulations can provide more realistic fields in the BrainWeb anatomy.

## Magnetization evolution

The engine integrates the RF and gradient event timing from the prepared IR. Selective RF pulse profiles are calculated with Bloch simulation. Extended phase graphs (EPG) track transverse and longitudinal configuration states: RF rotations mix the states, gradient-induced dephasing shifts their orders, and relaxation attenuates their amplitudes. An observable echo is obtained when a configuration state rephases during an acquisition.

Tissue elements with similar excitation and relaxation properties are grouped. BlochSim fits a temporal subspace to the magnetization at the echoes and calculates low-rank readout modulation between them. This avoids simulating each subvoxel isochromat for every ADC sample. It is an approximation to the evolution of the spin ensemble, not a fully time-resolved Bloch simulation.

## Spatial encoding

Let $m_t(\mathbf r)$ denote spatial images of the temporal basis coefficients and $w_t(n)$ the corresponding weights at ADC sample $n$. The signal in receive channel $c$ is approximately

$$
S_c(n) = e^{i\psi_n}\sum_t w_t(n)\int
s_c(\mathbf r)m_t(\mathbf r)e^{-2\pi i\mathbf k(n)\cdot\mathbf r}
\,d\mathbf r.
$$

Here $s_c$ is the complex receive sensitivity, $\mathbf k(n)$ is the trajectory derived from executed gradients and $\psi_n$ accounts for receiver phase demodulation. Position is in metres and the trajectory in inverse metres, in the same coordinate frame. Compressing the magnetization into a small number of images reduces the number of spatial Fourier transforms needed.

## Additional physical effects

| Effect | Representation |
| --- | --- |
| Diffusion | Isotropic attenuation $e^{-bD}$ along the acquisition's gradient trajectory. |
| Motion | Subject pose at each readout; receive coils remain stationary. |
| Gradient response | A gradient impulse response function filters the played moments. |
| Noise | Correlated complex Gaussian receiver noise. |
| Physiological field | Spatially uniform, time-varying frequency offset. |

## Assumptions and limitations

RF pulses are represented as ideal rotations at their centres; relaxation and some spatial phase variation during the pulse are omitted. Channel waveforms of parallel-transmit pulses are summed in the pulse-profile simulation rather than simulating each spatially varying channel waveform independently.

The model approximates intravoxel dephasing, selects coherence pathways and compresses temporal signals. Its accuracy depends on the sequence and phantom resolution. Motion is held constant during each readout; diffusion and physiological field variation are simplified. In particular, check EPI distortion against progressively finer tissue sampling.

These approximations are appropriate for many development and regression-testing workflows but cannot certify physical scanner behaviour. Refer to the {doc}`../technical-reference/virtual-scanner` for numerical assumptions and implementation details.

## Reference

Weigel M. (2015). Extended phase graphs: Dephasing, RF pulses, and echoes – pure and simple. *J Magn Reson Imaging*, 41:266–295. [doi:10.1002/jmri.24619](https://doi.org/10.1002/jmri.24619).
