# How the run worked: Q157x5_49_157-5_245

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_49_157-5_245

Page: cote 157-5, scan 245. Written by tools/done.py from out/progress.log, 2026-12-03 15:41:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:07 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=13
2026-12-03 15:37:20 UTC  CROP  P02 P02_c01.jpg scan_box=1137,501,1427,588 size=700x210
2026-12-03 15:37:21 UTC  CROP  P03 P03_c01.jpg scan_box=1354,679,1628,768 size=700x227
2026-12-03 15:37:21 UTC  CROP  P06 P06_c01.jpg scan_box=778,1160,1106,1273 size=700x241
2026-12-03 15:37:21 UTC  CROP  P09 P09_c01.jpg scan_box=212,1722,369,1803 size=700x361 on=G05
2026-12-03 15:37:21 UTC  CROP  P12 P12_c01.jpg scan_box=203,2010,532,2091 size=700x172
2026-12-03 15:37:22 UTC  CROP  P13 P13_c01.jpg scan_box=436,2081,614,2159 size=700x307
2026-12-03 15:37:22 UTC  CROP  P13 P13_c02.jpg scan_box=1169,2061,1347,2133 size=700x283
2026-12-03 15:37:22 UTC  CROP  P13 P13_c03.jpg scan_box=236,2165,639,2298 size=700x231
2026-12-03 15:37:23 UTC  CROP  P14 P14_c01.jpg scan_box=1181,1095,1670,1242 size=700x210 on=G03
2026-12-03 15:37:23 UTC  CROP  P14 P14_c02.jpg scan_box=1181,1233,1668,1381 size=700x213 on=G03
2026-12-03 15:38:39 UTC  READINGS  places=7 letters=7 seen_sha256=1ef43b1ec983eb9ab10908b48af0218a467fb336e28f6676937a62bf34419bc0
2026-12-03 15:41:58 UTC  APPLY  places=7 changed=6 page_sha256=49e7c8f10903056b9bba1230128c8e88a9b91dc34c8ac446aefcb55b4c952d33 answers_sha256=4aca7ee7d3990a731b61fe0f8f6bca5f22a4f04bd9125f4a7cd6aa7233b9f5ff unknown_commands=0
2026-12-03 15:41:58 UTC  DONE  all conditions hold
```
