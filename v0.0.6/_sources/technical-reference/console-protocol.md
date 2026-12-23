# Console protocol

## Requests and responses

Each request is a JSON object carrying `call` and an `id` that every reply to
it repeats:

| `call` | Fields | Replies |
| --- | --- | --- |
| `plugins` | | `plugins`: the scanner-sequence plugin names |
| `recons` | | `recons`: the reconstruction plugin names, the shipped ones and those of `--recon-plugins` |
| `coils` | | `coils`: each coil's `name` and its `transmit` and `receive` channels |
| `version` | | `image`: the digest of the image the console runs in, named by `PULSERVER_IMAGE` as `<repository>@<digest>`; `latest`: the digest the registry publishes for that repository's `latest` tag; each `null` where it is not known |
| `list`, `validate`, `generate`, `import` | `plugin`, `block` | `status` and `reply`, as `pulserver design` answers; `design` for a generated or imported design |
| `exam` | `subject`, `coil` | `localizer`: the axial, coronal and sagittal images of the subject's phantom, as base64 DICOM files |
| `scan` | `design`, `rotation` (nine elements), `centre_mm`, `sound`, `recon` | At a speed, `preparing` about twice a second until the clock starts, the wall-clock time left in s or `null` before there is an estimate; `clock` and `duration` after each span played, a span lasting at least a second; when asked, each span's `sound` before its clock, once the clock reaches the span's `start`, as base64 of 16-bit little-endian stereo samples at `rate` Hz; `dicom` and `name` for each image the reconstruction returns, `text`, then `done` with the status |
| `cancel` | | Stops the scan in progress |

The `recon` field of a `scan` request specifies the reconstruction
plugin independently of the sequence plugin used for design generation.
When it is omitted, generated designs from shipped sequences use their
paired reconstruction (shipped sequences). Other designs, such as
imported chains, require an explicit reconstruction plugin; otherwise
an `error` response identifies the missing selection. If the console
uses an external reconstruction proxy, its listing contains only shipped
reconstruction plugins, but it accepts any plugin installed on that
proxy.

{meth}`Console.answer <pulserver_virtual_scanner.Console.answer>` processes
one request in the calling process and returns equivalent responses
without the `id`. This interface supports transports other than a
WebSocket, for example communication with a Web Worker running
pulserver next to a browser page.
