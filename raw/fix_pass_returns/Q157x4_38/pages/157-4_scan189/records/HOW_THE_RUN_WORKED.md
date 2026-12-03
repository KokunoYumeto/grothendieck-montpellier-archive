# How the run worked: Q157x4_38_157-4_189

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_38_157-4_189

Page: cote 157-4, scan 189. Written by tools/done.py from out/progress.log, 2026-12-03 16:28:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:38 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=27
2026-12-03 16:01:12 UTC  CROP  P01 P01_c01.jpg scan_box=536,81,992,185 size=700x160
2026-12-03 16:01:12 UTC  CROP  P01 P01_c02.jpg scan_box=1355,68,1531,183 size=700x457
2026-12-03 16:01:12 UTC  CROP  P03 P03_c01.jpg scan_box=1019,530,1618,741 size=700x247
2026-12-03 16:01:13 UTC  CROP  P04 P04_c01.jpg scan_box=587,1072,816,1192 size=700x367
2026-12-03 16:01:13 UTC  CROP  P04 P04_c02.jpg scan_box=918,1056,1177,1163 size=700x289
2026-12-03 16:01:13 UTC  CROP  P06 P06_c01.jpg scan_box=689,1356,908,1440 size=700x268
2026-12-03 16:01:13 UTC  CROP  P07 P07_c01.jpg scan_box=1273,1290,1388,1385 size=700x578
2026-12-03 16:01:13 UTC  CROP  P09 P09_c01.jpg scan_box=780,1424,1015,1499 size=700x223
2026-12-03 16:01:13 UTC  CROP  P10 P10_c01.jpg scan_box=268,1563,650,1651 size=700x161
2026-12-03 16:01:14 UTC  CROP  P12 P12_c01.jpg scan_box=257,1736,420,1844 size=700x464
2026-12-03 16:01:14 UTC  CROP  P13 P13_c01.jpg scan_box=511,1693,806,1771 size=700x185
2026-12-03 16:01:14 UTC  CROP  P25 P25_c01.jpg scan_box=1354,2108,1540,2205 size=700x365
2026-12-03 16:01:14 UTC  CROP  P27 P27_c01.jpg scan_box=1370,2199,1608,2314 size=700x338
2026-12-03 16:02:19 UTC  READINGS  places=11 letters=11 seen_sha256=fa8ea612791b820fdad198268b80903570d965eee42c1461d53618a26081cb3f
2026-12-03 16:04:05 UTC  CROP  P04 P04_c03.jpg scan_box=1070,1058,1190,1197 size=604x700
2026-12-03 16:04:05 UTC  CROP  X01 X01_c01.jpg scan_box=900,1818,1204,1917 size=700x228 on=G03
2026-12-03 16:06:08 UTC  APPLY  places=11 changed=8 page_sha256=5473d6e0617c05fb346020405a291ae2de220597ce36e6d4dc8164af46c4c4b3 answers_sha256=b37d94f50365f8d526768df865ae07166d484bc2e9c3046c1f593b0f02be92fa unknown_commands=0
2026-12-03 16:06:08 UTC  DONE  all conditions hold
2026-12-03 16:28:12 UTC  DONE  all conditions hold
```
