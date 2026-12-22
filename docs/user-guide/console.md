# Interactive console

The virtual scanner exposes Pulserver's sequence design and acquisition workflow through a WebSocket server. Use MaRGE to select a subject and coil, edit the protocol, display the localizer, prescribe the imaging volume and view reconstructed images.

## Run locally

On Linux or WSL, launch the console with the `system.txt` file from {doc}`virtual-scanner`:

```bash
mkdir -p sequences recon
pulserver-virtual-scanner console --plugins sequences --limits system.txt \
  --store designs --recon-plugins recon --host 127.0.0.1 --port 8765
```

The `--recon-plugins` option enables in-process reconstruction, including the shipped plugins. The directory can contain additional plugins. Use `--recon HOST:PORT` instead to transmit data to an external reconstruction proxy. In that case provide the proxy access to the design store or use `--push`.

The empty `sequences` and `recon` directories allow the shipped plugins to be discovered. Put custom sequence plugins in `sequences`, or add another search directory with `--plugins DIR`. Both plugin-directory options are repeatable; the first directory containing the requested plugin takes precedence. Set `--device cpu` or `--device cuda` to control simulation. The console accepts all browser origins unless you provide one or more `--origin` options.

## Run in Docker

A console image can be built from the repository. It includes a BrainWeb model, electromagnetic fields and shipped reconstruction plugins, so an exam does not need to download the phantom.

```bash
docker build -f docker/Dockerfile -t pulserver-virtual-scanner:local .
docker run --rm --name virtual-scanner \
  -p 127.0.0.1:8765:8765 pulserver-virtual-scanner:local
```

The image defaults to local reconstruction, real-time playback and the BrainWeb field maps. It accepts connections from `https://pulserver.github.io`, `http://localhost:8000` and `http://127.0.0.1:8000`. Supply additional options after the image name to override single-valued settings or extend the plugin and origin lists. For instance, append `--spacing 2` for 2 mm tissue sampling.

To use custom plugins, mount their directories:

```bash
docker run --rm -p 127.0.0.1:8765:8765 \
  -v "$PWD/sequences:/console/user/plugins:ro" \
  -v "$PWD/recon:/console/user/recon:ro" \
  pulserver-virtual-scanner:local
```

Plugin updates take effect on the next call. Symbolic links must resolve inside the container.

## External reconstruction with Gadgetron

The Docker Compose example in `docker/compose.yaml` runs the virtual scanner, Pulserver's reconstruction proxy and Gadgetron's Cartesian reconstruction server. The console writes its design into a volume shared with the proxy. The proxy enriches the MRD acquisitions from the design, forwards them to Gadgetron using `default.xml` and converts the returned images to DICOM for MaRGE. No local reconstruction plugin is used by this console.

From the virtual scanner repository root:

```bash
mkdir -p docker/plugins
docker compose -f docker/compose.yaml up --build -d
```

The `docker/plugins` directory may be empty: the shipped sequence plugins are still available. To use another directory of sequence plugins or scanner limits, set `PULSERVER_PLUGINS` or `PULSERVER_LIMITS` to an absolute directory path before starting Compose. The latter must contain `limits.txt`.

The console is available on `ws://127.0.0.1:8765`, and the proxy and Gadgetron ports are internal to the Compose network. Start an exam on the vial phantom and select a Cartesian GRE acquisition to exercise Gadgetron's default pipeline. In the installed scanner's Python environment, the same smoke client used for the console image can check that images return:

```bash
python docker/smoke.py ws://127.0.0.1:8765
docker compose -f docker/compose.yaml down
```

The named design volume persists when the services stop. This example uses the upstream Gadgetron image's `latest` tag; pin its digest for repeatable experiments. It is an alternative reconstruction workflow, not a claim that Gadgetron supports every shipped sequence or reconstruction plugin.

## Connect MaRGE

Open [MaRGE with the local console address](https://pulserver.github.io/MaRGE/?console=ws://127.0.0.1:8765). For a local MaRGE build, set `MARGE_PULSERVER` to `ws://127.0.0.1:8765`. The available protocols, subjects and coil configurations depend on the running console.

The localizer is generated directly from the subject's proton density. Every subsequent scan starts at equilibrium and uses the same phantom tissue model. A subject named `brainweb`, or any subject in a console with electromagnetic field maps, uses BrainWeb; other subject names use the vial phantom.

For a worked interactive acquisition with screenshots, see {doc}`../examples/marge`. For developers writing another console frontend, see the {doc}`../technical-reference/console-protocol` specification. To use the console workflow directly in Python, see {doc}`../examples/first-scan`.
