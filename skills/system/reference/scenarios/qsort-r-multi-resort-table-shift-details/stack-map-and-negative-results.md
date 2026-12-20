# qsort_r OOB — stack map, glibc paths, negative results

Detail for `../qsort-r-multi-resort-table-shift.md`. Layout is the HTB "Last Resort" binary on glibc 2.35 under qemu-x86_64-static unless noted.

## Stack map beneath the table (LD_PRELOAD qsort interception)

Qwords below `base` (= `sort_function`'s `buf`):

```
qword[-13]..[-16]  sort_function int locals (positive)
qword[-17]         PIE+0x1b48 (qsort_r return address into sort_function)
qword[-18]         qsort_r saved RBP (= sort_function rbp)
qword[-19] BEFORE  stack pointer (variable, typically libc-region)
qword[-19] AFTER   buf_addr  <- would be a format-string-via-input target if reachable
qword[-20]         self-pointer (frame's own address)
qword[-25]         buf_addr (after qsort)
qword[-26]         PIE+0x4080 (= &stdout copy-reloc; holds libc FILE*)
qword[-28+]        libc pointers
```

If walks could reach qword[-19] (10 qwords / 20 int slots below `format[3]` at qword[-9]), `format[3]` would equal `buf_addr` and Sort 2's print would read buf content as a format string. Walks cap far short of that, so it is unreachable; neither this dump nor the R14 sweep found a stack/libc pattern in any buf position.

## The five `__qsort_r` paths (glibc 2.35 `msort.c` lines 164–299)

1. `s > 32` → indirect sort (unreachable; binary caps element size ≤ 8).
2. `size < 1024` → alloca path → `msort_with_tmp` directly, no `_quicksort` walks.
3. `size >= 1024 && size/pagesize > phys_pages` → `_quicksort` directly (unreachable; size ≤ 1024 here).
4. `size >= 1024 && malloc fails` → `_quicksort`. The only walks path, reached when RLIMIT_AS is too low for the malloc.
5. `size >= 1024 && malloc OK` → msort.

## Counter slots and resort resets

The sort loop resets input counters `(input_byte_offset, input_iter)` at offset `0x1a56` before the input loop and print counters at `0x1b57` before the print loop. They live at q-14 (input) and q-13 (print). Resort `y` jumps to `0x1890`, skipping the prologue so the table persists, but the resets run every iteration: q-14 is always 0 before qsort, q-13 is non-zero from iteration 2 (prior print's final values). Walks in iteration 2+ may pass q-13 but stop at q-14 — at most one qword deeper, which unlocks nothing.

q-13 itself is `[rbp-0x478, rbp-0x474]`, the print-counter pair. The prologue does not initialize it (only `size_choice`, `direction`, `num` are zeroed), so on iteration 1 it holds caller-frame residue; its high 4 bytes being 0 is the probabilistic ceiling on walk depth and drives the PIE-leak rate. On resort it holds `(1024, 256)`, both positive, and walks then stop at the next zero int32 (q-23 in the dump, depth 46) — but only the first walk goes deep, because it inserts a 0 sentinel that blocks the rest.

## Negative results by round (HTB "Last Resort", NOT_SOLVED)

Cumulative: 500+ experiments through R14 (2026-05-20); 550 live trials with 0 libc hits (Wilson 95% upper bound < 0.18% per attempt). 89 solvers at 4.9 stars, no public writeups as of the last round.

- **R4** (121 experiments): walk-stop conditions confirmed; ASLR lottery dead (80 trials × 4 patterns, depth invariant); multi-resort Sort 2 EOFs across 15 chain configurations.
- **R5**: menu fully enumerated (3 main + 4 settings + 8 colors) — no hidden options, no scanf format-string, no out-of-range index; non-numeric scanf input loops forever (DoS only); negative limits accepted, no leak. 8-byte `num=2..16` clean (small path), `num=128` (1024 bytes) consistently crashes. Outlier must be 0. 50 trials: PIE rate 20% ± 5%, zero libc residue.
- **R7**: glibc source read; qemu LD_PRELOAD rig built; lockstep constraint confirmed for all shift/size combinations.
- **R8** (300 live trials): 2-zero pattern 30/71 PIE leaks (42%); 3-zero and 1-zero-at-128 patterns 0/71 and 0/73; 0 libc hits. HTB API note: the platform may expose `docker_ports` (array) instead of `docker_port`; fall back to `docker_ports[0]` or the target looks unavailable.
- **R9** (125 experiments, 5 categories, all negative): timing oracle bimodal 57ms/100ms reveals only that walks happened; outlier value space exhausted; `num=256` structurally required; rlim sweep (0 rejected; 1–1048576 all same paths, msort only ≥ ~16MB); resort chains 10/20/50 and mid-resort size flips produce only zeros/INT_MIN or the deterministic `[-19, 28, 0, …]` truncation pattern.
- **R10–R11** (2026-05-19): write direction characterized — rotation corrupts the table but the high half of any overwritten pointer becomes the old low half (non-canonical). 1-zero-at-255 half-leak of PIE_HIGH at ~60%. Partition-phase forward OOB defended by median-of-three. Qualys's advisory agrees precise overwrite control is layout-dependent and RIP control needs extra primitives.
- **R14** (2026-05-20, 88 trials, outlier counts 25–100): the only non-trivial buf value is PIE_HIGH at `buf[N-1]` for N outliers. No stack (`0x7FFF`), libc (`0x7F…`), or uninitialized values anywhere. Effective walk depth is 1; the 2-walk full PIE leak needs the specific depth-2 case.
