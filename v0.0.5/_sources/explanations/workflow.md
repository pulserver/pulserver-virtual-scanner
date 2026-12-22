# Virtual acquisition workflow

```{admonition} TL;DR
:class: tldr

- Pulserver prepares and stores the sequence; the virtual scanner uses the executed IR to simulate complex raw data from a phantom.
- The raw data follow the same MRD interface as physical measurements. Pulserver retrieves the stored design to enrich the data and run reconstruction.
- The standalone package coordinates the virtual acquisition; it is not another sequence design or reconstruction framework.
```

## What the simulator replaces

On a physical scanner, the interpreter executes a prepared sequence and the receiver digitizes the MR signal. The virtual scanner replaces those stages with a signal simulation. It consumes the same Pulserver intermediate representation (IR), which encodes the played RF, gradient and acquisition events.

```{figure} ../_static/workflow.png
:alt: Sequence design and preparation, virtual acquisition, and MRD enrichment and reconstruction.
:width: 100%

The design store connects the prepared acquisition to the reconstruction. Only the measurement of the signal is replaced by simulation.
```

The virtual scanner integrates the played gradients and RF timing, computes the magnetization of the digital subject and generates complex multichannel readouts. It can save these data to ISMRMRD or stream them as an acquisition to Pulserver's reconstruction proxy. The scan and design identifiers in the MRD header link the readouts to the sequence files in the design store. The proxy uses those files to enrich the acquisitions with labels, trajectories and other reconstruction metadata.

## Development workflows

For sequence design, simulate the prepared acquisition and inspect the raw signal, contrast and k-space phase. For reconstruction development, use a known phantom to test the acquisition and reconstruction together, including coil sensitivity, geometry and off-resonance. For interactive workflows, reuse the sequence design and reconstruction plugins in an exam with a browser-based console.

Regression tests can run entirely without scanner hardware, using the same prepared designs and reconstruction interfaces. This tests algorithm and software behaviour; it does not establish hardware execution, RF or gradient safety, nor clinical image quality.

## Package responsibilities

Pulserver owns sequence preparation, IR playout and reconstruction orchestration. BlochSim implements magnetization algorithms, and BARTorch implements spatial encoding and reconstruction operators. The virtual scanner owns the digital subject, coil configuration, virtual measurement and its console. The current Fourier engine retains some magnetization and encoding logic from the original Pulserver implementation; these parts are being consolidated into the appropriate numerical libraries without changing the user workflow.

For details of the physical assumptions, see {doc}`virtual-scanner`. For file and wire interfaces, see [Pulserver's technical reference](https://pulserver.github.io/pulserver/latest/technical-reference/index.html).
