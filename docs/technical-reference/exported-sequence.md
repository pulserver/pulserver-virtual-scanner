# Export of played sequences

The private `_export.export` utility writes the RF and gradients executed by the IR as a standard Pulseq 1.5.1 sequence, for regression checks of the representation. Each exported block has the actual executed duration.

- **RF.** Preserves waveform samples, timing, offsets (including ppm terms resolved at the conversion field), centre and usage. Parallel-transmit samples are summed using the same unit-sensitivity approximation as the virtual engine. Frequency offsets are stored separately from the sample phase.
- **Gradients.** Writes all three physical-axis waveforms, with block and prescription rotation already applied. `NOROT` segments omit the prescription rotation. Steps from and to zero are represented by 10 ns ramps in the time shapes. No rotation extension is required.
- **ADC.** Exports windows without their receiver offsets; returns the receiver phase of each sample separately, for demodulating reference signals.

The text format writes gradient amplitudes to six significant figures. An exported sequence under oblique prescription therefore reproduces the played trajectory to a relative precision of approximately $10^{-5}$ of its extent, rather than bit for bit.

This utility validates what the IR executes rather than merely the original sequence design. It is not a public simulator interoperability API.
