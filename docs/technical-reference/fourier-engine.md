# Fourier engine implementation

The Fourier engine builds a scan model from the IR and generates specified ranges of readouts. This is an implementation reference; the public interface is {func}`~pulserver_virtual_scanner.simulate` or {class}`~pulserver_virtual_scanner.Scan`. Internal class names and constants are not public API.

The implementation is in `_fourier.py`, with the timeline in `_timeline.py` and native gradient integration and echo search in `src/cpp/fourier/`. During the extraction, this code retains parts of the original engine while BlochSim and BARTorch interfaces are consolidated.

## Timeline and pulse profiles

The cumulative gradient moment is stored in logical coordinates, including each block's rotation. A `NOROT` block is executed in physical coordinates and transformed back to logical coordinates using the inverse prescription. Excitation and refocusing define the trajectory origin at their RF centres. Each file begins without a preceding excitation.

Pulses with identical samples and amplitudes reuse one profile. For a pulse of duration $T$:

| Quantity | Current implementation |
| --- | --- |
| Frequency profile sampling | $1/(16T)$ spacing, typically within $\pm64/T$. A coarse search at $1/T$ spacing extends to the outermost exciting band, capped at $\pm1024/T$ or the raster Nyquist frequency. |
| Profile truncation | Relative rotation below $1/128$. |
| Constant gradient detection | Five samples within RF; change below $10^{-6}$ of the largest gradient axis. |
| Joint position-frequency profile | For a changing gradient with a fixed direction, 8 grid points per resolution element ($1/T$ in frequency; inverse excitation k-space extent in position), at most 256 along either dimension; bilinear interpolation. |
| Gradient direction changes during RF | Frequency-only profile. |

The initial echo search evaluates 64 samples over the ADC window, then refines the nearest candidate to the trajectory origin. Candidate pathways are free induction and echoes from one or two preceding intervals. When excitation produces less than half a cycle of dispersion across a voxel, the free-induction pathway is selected.

## Grouping and EPG events

The voxel size along each logical axis is the minimum of the encoding resolution $1/(2k_\mathrm{max})$, the full width at half maximum of the RF selection profile along that axis, and the subject extent. A pulse selector comprises gradient, frequency and profile. If the sequence has more than 16 distinct gradients (e.g. ZTE) selectors use frequency alone, with an off-centre frequency correction obtained by fitting the prescription offset across the pulses.

Elements exposed to similar flip angles under every selector form a group. Relative flip angles are quantized by halving from $2^{-7}$ to $2^{-4}$, then in steps of 0.05 from 0.1 to 2. Groups containing in total less than $10^{-3}$ of excited density are merged into nearby retained groups; elements not excited by any pulse are removed. A station combines excitations with common selection and the relevant readouts.

An interval induces one EPG order shift when the median dephasing across a voxel for that interval exceeds half a cycle (with a small numerical margin). Repetition-dependent moments count if they do not cancel between adjacent RF pulses. Each station constructs an event stream from its pulses and readout echo times. BlochSim evolves this stream for each combination of tissue class, off-resonance bin and transmit amplitude bin. Tissue element signals are bilinearly interpolated from these combinations.

Transmit amplitude bins have spacing 0.05 of nominal amplitude. Off-resonance bins are used when an interval between RF pulses does not shift states; their spacing is the smaller of the frequency for 0.3 rad phase over the longest excitation-to-echo interval and $1/32$ of the inverse shortest interval, bounded to 0.5–16 Hz.

The magnetization event stream uses the prescription centre as the phase reference. RF phases are corrected for the cumulative gradient moment at that position, and readout phases for the preceding RF reference. This avoids artificial phase cycling for off-centre balanced or unspoiled sequences.

For periodic phase, timing and shift schedules, the engine simulates successive periods until the relaxation bound on transient deviation is below $10^{-3}$ of equilibrium magnetization. The periods after convergence reuse the last period's readout response; the engine tries up to 64 periods.

## Basis construction

The temporal subspace is obtained from a singular-value decomposition of the echo signals for the station's tissue groups and field combinations. The default relative residual target is 1%, with at most 32 terms. Large sets are subsampled to fit the basis, then projected.

Relaxation, dephasing and off-resonance within a readout are sampled for each $T_2$, $T'_2$ pair at frequency intervals no greater than 0.5 Hz. A randomized range finder compresses that set to the same residual target, with linear interpolation in frequency. Pairs of echo-time and readout basis terms are compressed using up to $2^{16}$ sampled tissue elements.

## Spatial encoding and batches

The encoding grid spans at least two logical axes. It covers 1.25 times the largest k-space frequency and has at least 16 points along each axis. If the subject lattice is finer, the lattice itself is used: the element spectrum is applied at each sample, with the trajectory folded into the periodic lattice spectrum. Otherwise, the adjoint NUFFT spreads the elements onto a grid and their sinc spectrum is applied there.

Receive sensitivities are sampled on a grid with spacing no greater than 4 mm and linearly interpolated to the image grid. The engine transforms each coil-weighted basis image using BARTorch's Fourier operators and applies the spatial-centre and receiver-demodulation phases at every sample.

Readouts are generated in batches, increasing from $2^{18}$ to $2^{21}$ samples, to amortize the cost of transforming the spatial basis images.
