# Scan clock and gradient sound

{class}`~pulserver_virtual_scanner.Scan` releases blocks of the virtual acquisition together with their readouts and optional gradient sound. Each span consists of complete IR blocks and lasts at least the requested interval, except for the final remainder.

For a playback speed specified in scan seconds per wall-clock second, spans are released when the scaled wall clock reaches their end. Without a speed, data are released as fast as simulation permits.

## Scheduling

A simulation thread computes stretches ahead of release. A stretch ends after the minimum requested duration when the cumulative sample count crosses a multiple of $2^{18}$, or at the end of the scan. One stretch may contain multiple shorter playback spans.

The clock start is delayed if necessary to allow simulation to stay ahead of the playback. Computation time estimates use the elapsed time per ADC sample for acquisition stretches, and per unit of scan duration for stretches without ADC events. When a stretch misses its deadline the clock pauses until its data are ready, then subsequent spans maintain the requested playback speed. Raw data are streamed in acquisition order.

## Gradient sound

The stereo sound uses the same convention as MATLAB Pulseq's gradient sound: physical x on the left channel, y on the right, and half of z on each channel. It is smoothed with a Gaussian window of $2\,\mathrm{round}(f_s/6000)+1$ samples, at sampling frequency $f_s$, and scaled such that the loudest sample of the entire scan is 0.95. Each span includes neighbouring gradient samples in the convolution, preventing discontinuities caused by independently filtering each span. The concatenated sound matches the design's `Sequence.sound` under the same prescription to the precision of the cache.
