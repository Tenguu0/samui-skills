# qsort_r OOB walks + multi-resort table shift

## When to use

A binary calls `qsort()`/`qsort_r()` with a custom comparator and has a sort entry point whose "resort?" prompt loops back **without re-initializing** the stack-allocated comparator table. Fingerprints, from HTB "Last Resort" (offsets below are that binary's; re-derive for others):

- glibc 2.35+, whose `qsort_r` falls back to `_quicksort` when its `malloc` fails. Ubuntu 2.35-0ubuntu3.8 patches do not touch `qsort.c`/`msort.c` (all 33 debian patches grepped), so upstream source is authoritative.
- `setrlimit(RLIMIT_AS, small)` available to force that malloc failure.
- Comparator with signed-subtraction overflow (e.g. `sub eax, ecx` on signed int), nontransitive at `INT_MIN`.

**Verdict up front:** this primitive reliably leaks PIE and nothing more. After 500+ experiments (rounds through R14, 2026-05-20) and 550 live trials with 0 libc hits (95% upper bound < 0.18% per attempt), the challenge stayed NOT_SOLVED. Time-box any binary with this fingerprint at ~50 experiments; if walks do not pass depth 4–5 visible shift, the path is closed and the intended solve needs a second vulnerability.

## Primary primitive: 4-byte sort OOB walks

Reduce memory first (`RLIMIT_AS = 16384`), then sort: `size_choice = 3` (4-byte int), ASC, `num = 256`, values all `INT32_MIN` except zeros at indexes 64 and 128.

- `num = 256` is structural: total bytes must exceed 1023 or `qsort_r` takes the alloca+msort path and no walks happen. The malloc-failure `_quicksort` path is the only walks path.
- The comparator sees `cmp(0, INT_MIN) = 0 - INT_MIN`, which overflows negative: "0 < INT_MIN". Insertion sort walks backward from each outlier, shifting positive 4-byte chunks up toward higher memory, and stops at the first chunk whose signed value is ≤ 0 (`cmp(0, neg) > 0`, `cmp(0, 0) = 0`).
- The 2-zero pattern is uniquely productive: `buf[0]` = low 4 bytes of `compar4_dec` = `PIE_BASE + 0x1342` low 32 bits, `buf[1]` = its high 4 bytes (`0x000055XX`). Validate `buf[0] - 0x1342` is page-aligned. Live leak rate ~42% (30/71), ~20% under the qemu rig; retry until it lands.
- 1 zero at index 128 leaks nothing (buf[0] is the inserted sentinel); 3 zeros leak nothing (each inserted 0 blocks the next walk — walks never compound). A different half-leak works: `[INT_MIN]*255 + [0]` puts `PIE_HIGH` alone in `buf[0]` at ~60%, useful as a cheap filter.
- The outlier value must be 0. Positive outliers walk but land in `buf[0..1]` obscuring the leak; negative outliers and `INT_MIN+1`-style values produce no walks; random values only echo back as false positives.
- The print format slot is shifted to a narrower string by the same walk (for the 4-byte sort, `format[2]` ends up `"%hd"`; other size/shift pairs give `"%d"`/`"%hhd"`), so printed values are truncated — a marker `0x4141414141414141` in buf shows as `0x0000000041414141`. Small non-zero multi-resort output such as `[-19, 28, 0, …]` is deterministic truncation of static PIE data, not a leak: replicate ≥10 times before claiming one; real ASLR leaks vary.

Walk depth is shallow. Each outlier makes one walk, the first walk inserts a 0 sentinel at its stop point, and later walks stop there. Effective visible shift is 1 chunk usually, 2 in the leak case; an 88-trial sweep with 25–100 outliers saw only `PIE_HIGH` at `buf[N-1]` and no stack, libc, or uninitialized values anywhere. The probabilistic bottleneck is q-13, the uninitialized print-counter pair at `[rbp-0x478, rbp-0x474]`: walks stop where its high 4 bytes are 0. ASLR variation does not deepen walks (80 trials × 4 patterns, depth invariant), and no `rlim` value steers `qsort_r` down a new path (below ~1MB all hit malloc-fail; ≥ ~16MB hits msort).

8-byte mode is worse: `num = 2..16` takes the clean small path, `num = 128` (1024 bytes) consistently crashes — RBP is corrupted to `PIE+0x3dd8` mid-qsort and the `free([rbp-0x88])` crash is downstream — before any print.

## Multi-resort table shift: real, but not an amplifier

Resort jumps back after the table-init code, so the 12 PIE pointers (`format[0..3]`, `compar[0..3]`, `compar_dec[0..3]` at `rbp-0x470..-0x418`) and buf persist, corrupted by Sort 1's shift. Sort 2's lookup `[rbp+(size-1)*8-0x450]` reads the corrupted qword. After a 2-chunk shift, the `compar3` slot holds the old `compar2` (16-bit signed-sub, nontransitive at `INT16_MIN`), the `compar4` slot holds the old `compar3` (32-bit comparator applied to 8-byte data, reading only the first 4 bytes), and `format[3]` holds `"%d"`.

It does not escalate, for one structural reason: **format and compar shift in lockstep.** `format[i]` and `compar[i]` sit 8 chunks (4 qwords) apart and move by the same amount per walk. Any shift placing libc residue at `format[i]` simultaneously puts a rodata format string (`"%ld"`, non-executable) at `compar[i]`, and qsort crashes before the print phase. For every shift K ≥ 1 and every (Sort 1, Sort 2) size pair, either the compar slot is rodata, the format slot is a truncating `"%d"`/`"%hd"`/`"%hhd"`, or scanf reads with the wrong format. Libc-residue-as-format is unreachable, and format slots only ever receive other PIE rodata strings, never user values.

Empirically Sort 2 mostly EOFs, returns all-zero/all-`INT_MIN`, or shows the deterministic truncation pattern; chains of 10–50 resorts add nothing (50 breaks the pipe). Counters do not help either: input counters reset each iteration (q-14 is always 0 before qsort) and print counters reset before printing, so resort walks get at most one qword deeper than Sort 1. The one visible side effect is size desync after deep walks — sent size 3 behaves as size 2, sent size 4 as 3 or 4, sent size 1 sometimes crashes — which is format-slot shift, not a new primitive.

## Write direction: rotation corrupts, pointers come out non-canonical

The insertion-sort rotation also writes: it deposits `buf[run_ptr]` at the walk's stop chunk, corrupting table slots. Depth varies with the PIE base — if `(PIE_LOW + 0x1342)` has its top bit set, that chunk reads negative and walks stop at chunk -2 (shallow); if clear, walks continue through compar/format slots and even locals like `size_choice`. Shallow Sort 2 ASC still works because `compar4` (chunk -10) is intact; DESC calls the corrupted `compar4_dec` and segfaults or behaves unpredictably.

Targeted hijack fails on address construction. For `compar4_dec` to become e.g. `printf@plt` (`PIE_BASE + 0x1080`), chunk -2 must receive `PIE_LOW + 0x1080` while chunk -1 keeps `PIE_HIGH`. Rotation instead gives chunk -1 the **old** chunk -2 value, `PIE_LOW + 0x1342`, so the corrupted pointer is `(PIE_LOW + 0x1342) << 32 | buf[run_ptr]` — top 16 bits uniformly random, non-canonical with overwhelming probability, #GP on call. The rotation source is also uncontrollable (almost always `INT_MIN`, yielding `(PIE_HIGH << 32) | 0x80000000`, unmapped), and a leak-then-exploit two-connection attack fails because socat fork+exec re-randomizes PIE per child. A two-rotation chain puts buffer values in both halves, but the source positions are set by qsort's behavior, not the attacker. The partition phase offers no forward OOB either: median-of-three always plants `buf[mid] = mid_val`, so the collapse-walls scan stops there. Qualys's advisory on this bug class says the same: precise overwrite control is layout-dependent and RIP control needs additional primitives.

## Why PIE alone is not enough here

- No libc leak means no libc gadgets, and PIE-only ROP is infeasible: `pop rbp; ret`, `leave; ret`, `jmp rax` exist, but no `pop rdi/rsi/rdx/rax`, and the PLT has no `system`/`execve`/`open`/`read`.
- `.bss` copy-relocations at `PIE+0x4080..0x40a8` hold libc `stdout`/`stdin`/`stderr` FILE pointers; after the PIE leak their addresses are known, but nothing reads their contents, and walks never shift a format slot to `.bss`.
- No rodata format string contains `%s`, `%n`, `%p`, or a useful multi-arg chain. The widest, `"%lu, the maximum is %lu\n"`, prints the same register value twice (`rsi` = `rdx` at the print call), so even hijacking the format pointer to it leaks nothing new.
- The rest of the surface is clean: menu fully enumerated (3 main + 4 settings + 8 colors), no hidden options, no scanf format-string, no out-of-range index; non-numeric input just re-prompts forever. Timing is bimodal (57ms/100ms) but reveals only that walks happened, not byte content.

Remaining theoretical escapes, none observed: an ASLR alignment where `PIE_LOW + 0x1342` has top 16 bits zero (~0.004%, ~25,000 attempts), a buffer arrangement making rotation produce a canonical pointer, an input pattern producing far deeper walks, a glibc-version-specific `qsort_r` path, or a second bug elsewhere (signal handler, scanf format-string in writable `.data`, race in setrlimit/qsort_r, multi-connection state leak, or a bug in the mem-reduce or another menu function). 89 solvers exist with no public writeup; if one surfaces, update this file.

## Defense / detection

The bug needs all three: a signed-subtraction comparator that overflows on the element type, a stack function-pointer table beside the buffer with no bounds check, and a malloc-failure path into `_quicksort`. Fix the comparator with a saturating three-way compare, `return (a > b) - (a < b);`. Detect dynamically by wrapping `qsort` + comparator via LD_PRELOAD and watching for comparator calls whose `a`/`b` pointers fall outside the buffer range.

## Detail Files

- `qsort-r-multi-resort-table-shift-details/exploit-and-debug-rig.md` — pwntools PIE-leak snippet, shallow/deep and size-desync probes, print-loop register state, and the qemu + gdb-multiarch + LD_PRELOAD rig for Apple Silicon. Open it with `muse.read` when reproducing the leak or debugging locally.
- `qsort-r-multi-resort-table-shift-details/stack-map-and-negative-results.md` — qword stack map below buf, the five `__qsort_r` paths, counter-slot/reset mechanics, and round-by-round negative results (R4–R14). Open it with `muse.read` before re-testing any hypothesis this file calls closed.
