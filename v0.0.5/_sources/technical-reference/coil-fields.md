# Coil models and field maps

## Analytic coils

The uniform body coil is a single transmit and receive channel with unit sensitivity. The 8-channel transmit coil uses BART's `HEAD_2D_8CH` model, constant along z. The analytic 48- and 32-channel receive arrays consist of 7 cm circular loops distributed over an ellipsoidal helmet. Each receive sensitivity follows $B_x+jB_y$ from the Biot–Savart law. The fields are sampled over a 25.6 cm cube around the isocentre and linearly interpolated.

The root-sum-of-squares receive magnitude is normalized to one at the isocentre. The transmit sensitivities follow the quasi-static reciprocity convention (complex conjugate of the corresponding receive sensitivities). The default transmit shim uses weights of magnitude $1/\sqrt N$ and aligns channel phases at the isocentre. For weights $w_c$ and transmit sensitivities $s_c^+$,

$$
b^+(\mathbf r)=\sum_c \overline{w_c}s_c^+(\mathbf r),
\qquad \sum_c |w_c|^2=1.
$$

The normalization matches nominal pulse amplitude at the isocentre with the default shim. These analytic models omit dielectric effects. They are intended to represent spatial sensitivity variation, not specific commercial hardware.

(vs-coils-from-field-maps)=
## Electromagnetic field maps

The alternative field-map configuration uses mariepy/MARIE 3.0 electromagnetic simulations of the body coil, 8-channel transmit coil and the two receive arrays loaded with the BrainWeb head. For time dependence $e^{+j\omega t}$, mariepy writes the circular components $B^\pm_c=\mu_0(H_x\pm jH_y)$. With $B_0$ along $+z$, the effective transmit field is proportional to $\overline{B^-_c}$ and receive sensitivity to $\overline{B^+_c}$. The maps are normalized by the same conventions as the analytic models. Outside the head the maps use the nearest interior voxel; between voxels they are linearly interpolated.

For each transmit coil, the maps include virtual observation points (VOPs) generated from the same fields. The design limits use these VOPs, the default shim and the drive per hertz of nominal pulse amplitude,

$$
\frac{2\sqrt N}{\gamma\sum_c |B^-_c(\mathbf 0)|},
$$

in the maps' drive units. Pulserver uses the selected coil's data in its SAR checks. See [Pulserver safety checks](https://pulserver.github.io/pulserver/latest/explanations/safety-checks.html). This simulated configuration does not establish safety on physical hardware.

## Susceptibility-induced field

BrainWeb models the head as water with volume susceptibility −9.05 ppm in air with susceptibility 0.36 ppm. The field perturbation is obtained by convolving the susceptibility difference with the dipole kernel $1/3-k_z^2/|\mathbf k|^2$. The constant and linear terms over the head are removed to approximate first-order shimming. The resulting field in ppm is converted to frequency using $\gamma B_0$.
