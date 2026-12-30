# F40 Cluster Renderer Lab — development only

Offline experiment for a BMW 118i F40 (2023), iDrive 7 07/2024.30, MGU Store 0.9.67, idv7lol 0.2.39 and cluster-render 0.11.6. This is **not** a renderer binary, an MGU Store app, a firmware patch or a vehicle-ready release. It cannot connect to a car.

## Observations

The supplied diagnostic log showed display-service loss approximately 881, 928 and 952 ms after a theme changed, across two themes. The app returned to factory instrumentation. The logged upload-budget ceiling was 5500 KB/s; this does not prove that the actual throughput reached that number or caused the fault.

The upstream renderer already has a shared adaptive upload governor and crash protection. Do not remove or bypass those guards. Upstream documentation:
- https://github.com/robertnisipeanu/idrive-apps/blob/8afcf2122ebf3f38fdda6ef2edf478f88d05b6d8/native/cluster-render/README.md
- https://github.com/ALMSTRA/idv7lol/blob/main/docs/troubleshooting/TROUBLESHOOTING.md

## Experiment

A mock 50 Hz scheduler gives latest gauge messages priority, paces decorative asset uploads, avoids catch-up bursts after a scheduler pause, and latches off on display loss, stale signals or loss of warning visibility. The illustrative mock budget is 2000 KiB/s; it is **not** a recommended vehicle configuration. No real-time latency, warning visibility, BMW ABI or recovery behavior has been validated.

Run locally on a computer:

    python3 render_lab.py

Six tests cover pacing, coalescing, observed incident timing, warning/data loss, startup prerequisites and a healthy synthetic trace.

## Next technical gate

1. Obtain upstream renderer incident logs from a safe, already-recorded session; do not reproduce the crash on the vehicle to collect them.
2. Review with upstream maintainer, identify root cause, and reproduce in a compatible bench/mock environment.
3. Integrate changes against pinned upstream version; verify host and target builds, protocol compatibility, measured end-to-end latency and stale-data behavior.
4. Qualified automotive bench validation must verify factory telltales, failover independent of the custom renderer, and cold boot/recovery before any vehicle-ready release. No bypass of existing safety controls.

Keep stock instrumentation active. No car installation instructions or automated deployment are included.
