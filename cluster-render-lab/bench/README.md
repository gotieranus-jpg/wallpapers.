# Native cluster-render bench experiment (not a Store package)

Upstream: robertnisipeanu/idrive-apps, commit
`8afcf2122ebf3f38fdda6ef2edf478f88d05b6d8`, component version 0.11.6, GPL-3.0-or-later.

This is a minimal, reversible configuration patch to the **real upstream source**,
not a new renderer implementation. It changes two existing defaults:
- ceiling 5500 → 3000 KB/s (an experimental comparison point, not measured safe);
- loss guard 2 → 1 strike (sole identified suspect is blocked at first confirmed
  loss after return of display service; ambiguous losses still follow upstream).
All other logic, slot arbitration, and factory warning yielding are untouched.
Existing ignition-cycle guard release is unchanged. No promise of zero latency,
no evidence that the high cap caused the original failure, and no claim that
this prevents the first blackout or independently guarantees stock warnings.

## Native host test
The supplied C++ test links the actual upstream Governor, LossGuard and logger,
and uses synthetic timing/health inputs. The upstream governor and loss-guard
regression suites also ran on the development computer. All passed.

A GitHub Actions workflow checks the patch against the pinned source and runs
those three programs. It does **not** build car binaries or produce a package.
The host build cannot test the BMW's actual RAMSES/Dcsm2 link, panel, latency,
warning display, ignition recovery, or ABI. The offline Python experiment remains
independent.

## Before considering vehicle deployment
Use an electrically isolated MGU/KOMBI bench (not an in-use road vehicle), with
an independently recoverable factory cluster and matching software. Confirm
hardware/firmware, recovery, warning/telltale integrity, stale data and load
measurements before any installation package is considered. Test the original
source baseline versus the proposed profile, with a qualified automotive
technician. Do not circumvent guard or safe-mode protections. No installation
manifest is supplied. No raw owner diagnostic images or logs are included.
