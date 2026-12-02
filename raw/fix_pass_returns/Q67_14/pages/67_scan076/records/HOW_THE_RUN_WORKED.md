# How the run worked: Q67_14_67_076

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_14_67_076

Page: cote 67, scan 76. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:26 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=13
2026-12-02 11:39:32 UTC  CROP  P01 P01_c01.jpg scan_box=1398,19,1679,141 size=700x304
2026-12-02 11:39:33 UTC  CROP  P02 P02_c01.jpg scan_box=585,247,846,367 size=700x322
2026-12-02 11:39:33 UTC  CROP  P03 P03_c01.jpg scan_box=1001,322,1301,475 size=700x357
2026-12-02 11:39:33 UTC  CROP  P03 P03_c02.jpg scan_box=672,351,782,466 size=670x700
2026-12-02 11:39:33 UTC  CROP  P05 P05_c01.jpg scan_box=235,737,522,842 size=700x256
2026-12-02 11:39:33 UTC  CROP  P08 P08_c01.jpg scan_box=591,1090,833,1184 size=700x272
2026-12-02 11:39:34 UTC  CROP  P09 P09_c01.jpg scan_box=1430,1023,1620,1133 size=700x405
2026-12-02 11:39:34 UTC  CROP  P10 P10_c01.jpg scan_box=698,1531,942,1622 size=700x261
2026-12-02 11:39:34 UTC  CROP  P11 P11_c01.jpg scan_box=192,1837,631,1931 size=700x150
2026-12-02 11:39:34 UTC  CROP  P12 P12_c01.jpg scan_box=674,1797,1079,1898 size=700x175
2026-12-02 11:39:35 UTC  CROP  P14 P14_c01.jpg scan_box=19,2249,140,2341 size=700x532
2026-12-02 11:40:25 UTC  READINGS  places=11 letters=22 seen_sha256=28f82d080aed1ed3d0670ae742c149f320769745410ba4363835c144b5fce066
2026-12-02 11:41:41 UTC  CROP  P11 P11_c02.jpg scan_box=1337,1685,1465,1780 size=700x520
2026-12-02 11:41:41 UTC  CROP  P02 P02_c02.jpg scan_box=1299,153,1625,267 size=700x245
2026-12-02 11:42:00 UTC  CROP  X01 X01_c01.jpg scan_box=1240,2012,1584,2110 size=700x199 on=G04
2026-12-02 11:43:30 UTC  APPLY  places=11 changed=8 page_sha256=adf628efdae718b8d9a78639d70459df10edb5569f4defbf6db9efe6703f7f23 answers_sha256=a844cbf68581b62837a0962fd5146ea20242f10d5a0f1388043fca459c9e4549 unknown_commands=0
2026-12-02 11:43:30 UTC  DONE  all conditions hold
2026-12-02 12:03:06 UTC  APPLY  places=11 changed=7 page_sha256=f14fc0bae70ac8eb91b74963b4e6771024ec75c34efee510148cfb8fb79f525a answers_sha256=2c1a0369c47f20172c0dc37e720f0b506a586888dac56843dc586bb8c3e3a865 unknown_commands=0
2026-12-02 12:03:06 UTC  DONE  all conditions hold
2026-12-02 12:17:02 UTC  DONE  all conditions hold
```
