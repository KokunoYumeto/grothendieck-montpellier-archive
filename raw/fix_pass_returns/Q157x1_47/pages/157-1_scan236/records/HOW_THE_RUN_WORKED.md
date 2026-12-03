# How the run worked: Q157x1_47_157-1_236

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_47_157-1_236

Page: cote 157-1, scan 236. Written by tools/done.py from out/progress.log, 2026-12-03 15:46:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:42:10 UTC  PLACES  places=5 pictures=5 his=0 placed_by_map=11
2026-12-03 15:42:53 UTC  CROP  P04 P04_c01.jpg scan_box=759,522,1085,654 size=700x283
2026-12-03 15:42:54 UTC  CROP  P06 P06_c01.jpg scan_box=1091,844,1233,930 size=700x424
2026-12-03 15:42:54 UTC  CROP  P08 P08_c01.jpg scan_box=229,1257,690,1344 size=700x132
2026-12-03 15:42:55 UTC  CROP  P09 P09_c01.jpg scan_box=1099,1185,1376,1279 size=700x238
2026-12-03 15:42:55 UTC  CROP  P10 P10_c01.jpg scan_box=523,1548,811,1656 size=700x262
2026-12-03 15:42:56 UTC  CROP  P07 P07_c01.jpg scan_box=230,1032,915,1184 size=700x155 on=G04
2026-12-03 15:43:59 UTC  READINGS  places=5 letters=5 seen_sha256=c44960736e6c21c6f5eb635a48bd39540f5e5c4f0f273c2900a9e2044486c321
2026-12-03 15:44:52 UTC  CROP  X01 X01_c01.jpg scan_box=1051,1154,1219,1205 size=700x213 on=G04
2026-12-03 15:46:24 UTC  APPLY  places=5 changed=4 page_sha256=f33ff4cf32753af51e47cb62af2cb5a44a750584b277723feddf61b61ea449e0 answers_sha256=bed5d12e80ff204998d7f48a190e1d27762e1085b13f5a3aed77107c88ecfff6 unknown_commands=0
2026-12-03 15:46:24 UTC  DONE  all conditions hold
```
