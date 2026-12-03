# How the run worked: Q157x5_71_157-5_359

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_71_157-5_359

Page: cote 157-5, scan 359. Written by tools/done.py from out/progress.log, 2026-12-03 18:31:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:27:54 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=21
2026-12-03 18:28:25 UTC  CROP  P01 P01_c01.jpg scan_box=744,108,867,178 size=700x398
2026-12-03 18:28:26 UTC  CROP  P08 P08_c01.jpg scan_box=1101,451,1273,555 size=700x423
2026-12-03 18:28:26 UTC  CROP  P12 P12_c01.jpg scan_box=1389,910,1552,1011 size=700x434
2026-12-03 18:28:26 UTC  CROP  P18 P18_c01.jpg scan_box=856,1574,1013,1642 size=700x303 on=M01
2026-12-03 18:28:26 UTC  CROP  P18 P18_c02.jpg scan_box=198,1636,433,1762 size=700x375 on=M01
2026-12-03 18:28:26 UTC  CROP  P20 P20_c01.jpg scan_box=409,2193,522,2275 size=700x508
2026-12-03 18:28:27 UTC  CROP  P22 P22_c01.jpg scan_box=32,2096,225,2316 size=614x700 on=G04
2026-12-03 18:29:29 UTC  READINGS  places=6 letters=6 seen_sha256=e4f5edf96f10a667a46a5230ab9e0c22c7596eaf6382729d345a6d5e7fe8b1fb
2026-12-03 18:30:07 UTC  CROP  X01 X01_c01.jpg scan_box=653,703,894,859 size=700x453 on=G02
2026-12-03 18:31:05 UTC  APPLY  places=6 changed=6 page_sha256=1392c93ba099431f30a2df21812739d4e024658c7502d44855cd11ad871dca0c answers_sha256=3b4d442cc838fe2303ab6a49a838b05f43a12c84a226be6b91e3c220cbb344b5 unknown_commands=0
2026-12-03 18:31:05 UTC  DONE  all conditions hold
2026-12-03 18:31:40 UTC  DONE  all conditions hold
```
