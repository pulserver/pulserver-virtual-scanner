# Acquisition and signal conventions

The Fourier engine operates on prepared Pulserver sequences. This page defines the waveform, trajectory and signal conventions; {doc}`fourier-engine` describes numerical approximations and discretization.

(vs-played-waveforms)=
## Waveforms and trajectory

Pulserver IR playout evaluates the executed waveforms, including RF and gradient amplitudes, timing, block rotation and the selected waveform for each block instance. The playout returns waveforms at times relative to the block start. Linear interpolation between waveform samples follows the IR specification; hardware-specific raster execution is not simulated. See [Pulserver's IR cache reference](https://pulserver.github.io/pulserver/latest/technical-reference/ir-cache.html).

The scanner integrates these gradients to obtain the trajectory $\mathbf k$ in 1/m. The logical-to-physical prescription matrix $R$ is applied after each block rotation, except in segments labelled `NOROT`. An excitation establishes a new trajectory origin and a refocusing pulse reverses the relative moment, using the RF centre stored in the IR. Each file of a chain starts at zero.

## Tissue and frequency

Analytic phantoms are sampled in squares and BrainWeb in cubes of width $\Delta$. Each tissue element carries proton density $\rho_j$, $T_{1,j}$, $T_{2,j}$ and $T'_{2,j}$, diffusion coefficient $D_j$ and frequency offset

$$
f_j = 10^{-6}\sigma_j\gamma B_0 + \gamma\,\Delta B_j + \Delta f,
$$

where $\sigma_j$ is chemical shift in ppm relative to water, $\gamma$ is the gyromagnetic ratio in Hz/T used by pypulseqpp, $B_0$ is in T, $\Delta B_j$ is the subject-induced field perturbation and $\Delta f$ is the common frequency offset. Equal relaxation parameters define a tissue class.

The frequency is assumed constant within a sampled element. When the tissue grid is coarse relative to the acquisition and susceptibility distortion stretches the image, this can create periodic intensity variations. Submillimetre BrainWeb sampling interpolates the field at the centres of the subdivided elements.

## RF and magnetization

RF pulses are represented as rotations at their centre. The on-resonance flip angle $\alpha$ and rotation phase are computed using pypulseqpp's relaxation-free Bloch simulation. The pulse profile $P(\delta)$ is the rotation angle from equilibrium at detuning $\delta$, normalized by the on-resonance flip angle. For a constant selection gradient $\mathbf g$ (Hz/m), the effective angle of element $j$ is

$$
\alpha_j = \alpha |b^+(\mathbf r_j)| P(\mathbf g\cdot\mathbf r_j + f_j - f_\mathrm{rf}),
$$

where $b^+$ is the transmit field relative to nominal amplitude. The rotation phase includes the transmit phase convention. A gradient varying along one direction during RF gives a joint position-frequency profile; a gradient whose direction changes during RF is approximated with a frequency-only profile. See {doc}`fourier-engine` for sampling and grouping.

For a zero-phase 90° RF pulse, the adopted convention rotates $+z$ to $+y$. An excitation of phase $\phi_e$ produces transverse phase $\pi/2 - \phi_e$. Parallel-transmit waveform samples are summed for the pulse-profile simulation (unit in-phase channel sensitivity approximation).

An EPG state shift represents intravoxel dephasing. The dispersion produced by gradient moment $\Delta\mathbf m$ across a voxel of size $\mathbf v$ is $\Delta\mathbf m\cdot\mathbf v$ cycles. The engine classifies intervals between RF and readout events as balanced or dephased and tracks the candidate pathway that passes nearest to the k-space origin.

## Temporal and readout evolution

Temporal basis functions $u_p$ span signals at the readout echo times. Within each readout, relative to its echo at $\tau=0$, relaxation and precession are represented by

$$
e^{-\tau/T_2},\qquad e^{-|t_u|/T'_2},\qquad e^{-2\pi i f_j\tau},
$$

where $t_u$ is the unrefocused evolution time. When off-resonance is not included in the EPG state evolution, the phase factor uses $t_u$ instead of $\tau$. A second basis $v_q$ spans these intra-readout factors. Combining and compressing the two bases yields spatial images $m_t(\mathbf r)$ and temporal weights $w_t(n)$, incorporating the tissue proton density.

The predicted signal of receive channel $c$ is

$$
S_c(n) = e^{i\psi_n}\sum_t w_t(n)\int
s_c(\mathbf r)m_t(\mathbf r)
e^{-2\pi i\mathbf k(n)\cdot\mathbf r}\,d\mathbf r.
$$

BARTorch performs Fourier encoding of the coil-weighted images. The rectangular support of each tissue element contributes its sinc spectrum. Encoding resolution is determined by the k-space extent; tissue sampling determines spatial discretization accuracy.

## Receiver demodulation and prescription offset

The receiver phase $\theta(t)$ advances from the ADC phase offset at the specified ADC frequency. The engine demodulates the signal with the corresponding receiver phase. In the IR the ADC phase modulation associated with residual field-of-view translation is not stored; the reconstruction proxy applies the remaining phase correction to the raw data. See [Pulserver's raw-data explanation](https://pulserver.github.io/pulserver/latest/explanations/raw-data.html).

For a logical offset $\mathbf d$ and prescription $R$, an object displaced by $R\mathbf d$ contributes phase $-2\pi (R\mathbf d)\cdot(R\mathbf k_L)=-2\pi\mathbf d\cdot\mathbf k_L$. The receiver demodulation removes this phase for a constant readout gradient. Where the gradient varies, demodulation removes its linear component about the window centre and the proxy corrects the residual. With the appropriate rotation and offset, a posed object yields the same encoded image as at the isocentre under the identity prescription (including reflections).

## Additional effects

Isotropic diffusion multiplies each readout by $e^{-bD}$, with

$$
b = (2\pi)^2\int |\mathbf k(t)|^2\,dt
$$

integrated from the last excitation, accounting for the refocusing sign. The diffusion term is omitted if all diffusion coefficients vanish or the maximum product of $b$ and $D$ is less than $0.01$.

For rigid motion, the subject is held at its pose at the readout echo throughout that readout. A point $\mathbf p$ in subject coordinates moves to $R\mathbf p+\mathbf s$ in scanner coordinates; the receive coils remain stationary. Thus,

$$
S_c(n) = e^{i\psi_n}e^{-2\pi i\mathbf k(n)\cdot\mathbf s}
\sum_t w_t(n)\int s_c(R\mathbf p+\mathbf s)m_t(\mathbf p)
e^{-2\pi i(R^T\mathbf k(n))\cdot\mathbf p}\,d\mathbf p.
$$

The engine rotates the trajectory, applies the translation phase and evaluates the receive field in the new pose. For performance, nearby poses share coil maps at discretized translation and rotation increments. A motion start of `"imaging"` is resolved to the last excitation at or before the first readout in the final acquisition file.

The GIRF filters the gradient moment along each physical axis so that trajectory, origins and dephasing use the filtered gradients. Physiological frequency offsets use the value at the excitation, rather than continuously evolving the surviving pathways throughout an echo train.

## Limits of the model

The engine does not model relaxation during RF or all phase variation across selective slabs. It approximates intravoxel coherence states, transmit waveforms and motion during readouts. Readouts before the first excitation in their subsequence return zero signal. The accuracy must be assessed for the sequence and physical effects of interest.
