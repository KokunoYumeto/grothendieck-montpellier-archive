# How the run worked: Q157x3_69_157-3_347

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_69_157-3_347

Page: cote 157-3, scan 347. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:07:36 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=19
2026-12-03 16:09:02 UTC  CROP  P01 P01_c01.jpg scan_box=748,28,797,91 size=544x700
2026-12-03 16:09:02 UTC  CROP  P02 P02_c01.jpg scan_box=749,190,884,241 size=700x264
2026-12-03 16:09:03 UTC  CROP  P03 P03_c01.jpg scan_box=661,426,749,499 size=700x581
2026-12-03 16:09:03 UTC  CROP  P04 P04_c01.jpg scan_box=268,600,581,687 size=700x195
2026-12-03 16:09:03 UTC  CROP  P06 P06_c01.jpg scan_box=445,908,507,984 size=571x700
2026-12-03 16:09:03 UTC  CROP  P07 P07_c01.jpg scan_box=922,887,1021,962 size=700x530
2026-12-03 16:09:03 UTC  CROP  P09 P09_c01.jpg scan_box=265,1133,397,1215 size=700x435
2026-12-03 16:09:03 UTC  CROP  P11 P11_c01.jpg scan_box=727,1156,1055,1267 size=700x237
2026-12-03 16:09:04 UTC  CROP  P12 P12_c01.jpg scan_box=573,1416,665,1511 size=678x700
2026-12-03 16:09:04 UTC  CROP  P12 P12_c02.jpg scan_box=1098,1386,1229,1464 size=700x417
2026-12-03 16:09:04 UTC  CROP  P14 P14_c01.jpg scan_box=245,1628,411,1717 size=700x375
2026-12-03 16:09:04 UTC  CROP  P16 P16_c01.jpg scan_box=1167,1779,1374,1856 size=700x260
2026-12-03 16:09:04 UTC  CROP  P19 P19_c01.jpg scan_box=543,2183,1199,2279 size=700x102
2026-12-03 16:10:54 UTC  READINGS  places=12 letters=12 seen_sha256=2bc5dbcb974be814e5010687b9c81d252a26fa3796f324472812ffb080544409
2026-12-03 16:11:50 UTC  CROP  X01 X01_c01.jpg scan_box=737,1470,932,1540 size=700x251 on=G05
2026-12-03 16:15:24 UTC  APPLY  places=12 changed=7 page_sha256=a4c1d2d48728607731786045bb18fc96291ccf8d52a9c9cc99976c140ae8de88 answers_sha256=1eafb208580defdb9728167c9f98627fb60d94e69681cec6184145f923758c56 unknown_commands=0
2026-12-03 16:15:24 UTC  DONE  all conditions hold
2026-12-03 16:17:43 UTC  APPLY  places=12 changed=7 page_sha256=a4c1d2d48728607731786045bb18fc96291ccf8d52a9c9cc99976c140ae8de88 answers_sha256=1eafb208580defdb9728167c9f98627fb60d94e69681cec6184145f923758c56 unknown_commands=0
2026-12-03 16:17:43 UTC  DONE  all conditions hold
2026-12-03 16:25:44 UTC  DONE  all conditions hold
```
