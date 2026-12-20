# Regression coverage

Physical and numerical regression tests use the executed IR, independent analytic references, retained Bloch reference signals and the real reconstruction infrastructure.

## Waveforms, timing and signal

- The played trajectories agree with the source design for fixtures and small instances of the shipped sequences. Oblique and reflected prescriptions agree with the transformed design; `NOROT` preserves its physical rotation convention.
- RF centres and played waveforms agree with the design, including centres away from the magnitude peak and fat-saturated EPI.
- Per-sample phase follows the excitation, refocusing and ADC timing. Fat precesses at its expected chemical shift at the conversion magnetic field, and RF fat saturation agrees with relaxation-free Bloch pulse simulation.
- The Fourier timeline selects the sampled echo and the appropriate coherence pathway. Spoiled trains shift states, flat subjects do not dephase across an absent dimension, and interleaved slices form distinct stations.
- The retained isochromat Bloch references check complex signal agreement for phantom slices, unspoiled and balanced steady states; tolerances depend on the fixture.
- Internal tests check periodic convergence, lattice element spectra and merging of low-density groups.

## Prescription and motion

- Objects rotated and translated to the prescribed field of view produce the same encoded image as at the isocentre, including EPI and spiral readouts that require residual phase correction during reconstruction.
- A subject held at a fixed pose agrees with a statically positioned phantom. Receive coil fields remain in the physical scanner frame.
- MRD enrichment preserves logical trajectory and acquisition geometry; the reconstructed images carry the prescribed physical centre and read, phase and slice directions.

## End-to-end and packaging

- The CLI records sample-for-sample equivalent raw data and can stream a generated acquisition through the reconstruction proxy. Incomplete acquisitions are rejected.
- Chunked and whole-scan simulations agree. Playback scheduling, clock pauses and resumption are tested, and concatenated gradient sound matches the sequence sound under the prescription.
- The played-sequence export preserves durations, trajectories, RF samples, offsets, centre and usage for the tested fixtures and shipped sequences.
- CI builds and installs wheels on Linux and Windows and executes a small GRE simulation, MRD round-trip and remote-console initialization; a Linux console image test performs an interactive scan and loads BrainWeb offline.

GPU numerical tests must pass separately before performance or equivalence claims are made for GPU execution.
