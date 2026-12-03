# How the run worked: Q157x5a_01_157-5_532

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_01_157-5_532

Page: cote 157-5, scan 532. Written by tools/done.py from out/progress.log, 2026-12-03 17:44:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:37:03 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=30
2026-12-03 17:38:16 UTC  CROP  P03 P03_c01.jpg scan_box=232,292,652,418 size=700x210 on=M01
2026-12-03 17:38:17 UTC  CROP  P05 P05_c01.jpg scan_box=1187,425,1535,515 size=700x181
2026-12-03 17:38:17 UTC  CROP  P06 P06_c01.jpg scan_box=603,619,696,695 size=700x572
2026-12-03 17:38:18 UTC  CROP  P06 P06_c02.jpg scan_box=669,524,1190,615 size=700x122
2026-12-03 17:38:19 UTC  CROP  P09 P09_c01.jpg scan_box=262,944,534,1041 size=700x250
2026-12-03 17:38:20 UTC  CROP  P22 P22_c01.jpg scan_box=1125,1800,1659,1970 size=700x223
2026-12-03 17:38:20 UTC  CROP  P24 P24_c01.jpg scan_box=405,2026,512,2118 size=700x602
2026-12-03 17:38:21 UTC  CROP  P26 P26_c01.jpg scan_box=1350,1937,1632,2035 size=700x243
2026-12-03 17:39:03 UTC  CROP  P31 P31_c01.jpg scan_box=271,115,811,634 size=700x673 on=page.jpg
2026-12-03 17:39:03 UTC  CROP  P31 P31_c02.jpg scan_box=7,945,475,1628 size=480x700 on=page.jpg
2026-12-03 17:40:24 UTC  READINGS  places=8 letters=8 seen_sha256=db780a723533b519910727fde18a1d1df2f7dad09b7aa149256e799516ab03ec
2026-12-03 17:42:33 UTC  CROP  X01 X01_c01.jpg scan_box=1000,857,1241,955 size=700x285 on=G02
2026-12-03 17:44:18 UTC  APPLY  places=8 changed=6 page_sha256=4f5d7e423f59c3439f430dfa93bbfa0eb4483a7f39cf988119c416a63c8b851d answers_sha256=38dd9e66924a8f533cb7a700cb703c8cde4ceae2c5a8dce085dee58b64083484 unknown_commands=0
2026-12-03 17:44:18 UTC  DONE  all conditions hold
```
