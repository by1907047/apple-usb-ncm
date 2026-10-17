# Known issues and roadmap

Current experimental status is in [OUT pipe recovery](OUT-PIPE-RECOVERY.md).
Older observations below are labeled historical; they are not results
for every later source revision. Recovery remains experimental, default-off
even in the alpha.2 test-signed package. Finite business passes do not establish fault-free
transport or long-term qualification.

## Resolved

- **Initiating USB3 OUT transaction error: caused by the old cable.** The
  maintainer has verified that the earlier USB3 stalls (upload succeeded, the
  next download timed out, then both directions stopped; native captures showed
  a real OUT transaction error followed by canceled send-timeout tails) came
  from the previously used cable, not from the driver. With a replacement cable
  the alpha.2 package passed its own [finite default-mode0 validation](2026-10-10-alpha2-validation.md).
  Historical failure records in [TESTING](TESTING.md),
  [HARDWARE-AB-20261008](HARDWARE-AB-20261008.md) and
  [OUT-PIPE-RECOVERY](OUT-PIPE-RECOVERY.md) are kept as evidence, not
  retroactively marked passed.
- **Locked reconnect: Mac accessory approval.** Failed reconnect while the Mac was
  locked was caused by macOS accessory approval. Current policy is
  Always Allow.

A damaged or marginal data cable can produce the same symptoms (a
charging-only cable does not enumerate at all). Before reporting a transfer
stall, retry with a known-good USB3 data cable and record the negotiated USB
rate.

## Open issues

Experimental pipe-only recovery (modes 2/3) and its terminal-failure callbacks
remain default-off and unqualified on the alpha.2 package. Recovery-mode
terminal pipe failures indicate disconnected; both pipes must successfully
start before the indication is restored. This is readiness, not a
packet-delivery watchdog or automatic device restart. Mode0/1 still ignores
initial pipe-start status for compatibility with the frozen data path; a
framework-owned IN recovery failure in those modes is also not surfaced as
disconnected. Function idle suspend remains disabled: the tested configuration
reports no remote wake from a suspended state; see
[power-management plan](POWER_MANAGEMENT.zh-CN.md).

1. **Long-duration qualification remains incomplete.** The two 600 s originals belong to `59d64b7`; newer RX revision `38709d3` passed its own 600 s original, with one narrowly supported native old-request-drain/reset/new-OUT/SHA recovery chain, and a separate default-mode0 C-file smoke. Its global analysis-quality gap remains. Natural credit Deferred wait and exhaustive ordinary queue-stop continuity are not natively covered. Overnight transfers, repeated hot-plug, genuine sleep/wake, port changes, memory/leak checks and power transitions remain open. See [revision-specific limits](OUT-PIPE-RECOVERY.md).
2. **Conservative SuperSpeedPlus link reporting.** Historically Windows advertised 480 Mb/s even on SuperSpeed because the code used KMDF AT_HIGH_SPEED. The Windows USBD-capability correction has now been natively built and tested: the observed SuperSpeed connection advertises 5 Gb/s. The Mac interface still shows a conservative 100 Mb/s label; that separate interface label is not the USB bus rate or measured payload throughput. SuperSpeedPlus is still conservatively reported as 5 Gb/s rather than an exact higher negotiated rate. A link-rate label is not measured payload throughput; cable/device maximum capability is not the negotiated bus rate.
3. **Upload/download asymmetry.** USB3 memory upload was slower than download in short measurements. No function-level cause or validated optimization has been established. File-upload measurements also include hashing, disk writes, flushing and acknowledgements.
4. **SMB can use the wrong path.** A USB-addressed share may still use an Ethernet multichannel fallback. Existing SMB observations cannot be presented as USB throughput. This repository does not disable SMB security or global multichannel behavior.
5. **Limited compatibility and trust coverage.** Only one Mac/workstation setup was tested. No Microsoft signature, WHQL/HLK qualification or normal Secure Boot + TESTSIGNING-off load result exists. Source INF architecture/build restrictions must not be broadened without testing.
6. **Build warnings and production signing.** Native build summaries for `9d3f3cb`, `59d64b7` and `38709d3` retain 70 Debug / 68 Release warnings; normalized comparisons found no new warnings. Earlier 53/51 summaries used a different counting method and do not prove a reduction. Alpha.2 is a neutral-path test-signed package with finite default-mode0 checks, not a warning-free build or certification. Its short-lived certificate expires on 2026-11-08 without a timestamp. Microsoft signing, normal Secure Boot load, experimental terminal-failure qualification and broader compatibility remain separate gates.

## Next milestones

- Qualify each exact new neutral-path package separately; preserve source/SYS identity, warnings, failed runs and private signing boundaries.
- Test software restart, physical reconnection and USB2 ↔ USB3 transitions separately, with exact source/SYS identity, bounded diagnostics, timeouts and reliable cleanup.
- Validate sustained bidirectional traffic, true sleep/resume and memory behavior on dedicated hardware.
- Improve exact SuperSpeedPlus rate/unknown handling without presenting a bus-class label as payload throughput.
- Evaluate authorized Microsoft signing and applicable HLK testing; release a binary only with an accurate trust label.

Passing portable CI is not acceptance of these milestones. A future fix must include a regression test and separate real-hardware evidence where the operating system or USB bus is involved.
