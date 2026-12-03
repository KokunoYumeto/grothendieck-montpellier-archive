# How the run worked: Q157x2_47_157-2_234

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_47_157-2_234

Page: cote 157-2, scan 234. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:01 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=24
2026-12-03 15:53:52 UTC  CROP  P01 P01_c01.jpg scan_box=269,81,818,158 size=700x98
2026-12-03 15:53:52 UTC  CROP  P04 P04_c01.jpg scan_box=1014,288,1105,362 size=700x569
2026-12-03 15:53:53 UTC  CROP  P05 P05_c01.jpg scan_box=1252,251,1377,315 size=700x358
2026-12-03 15:53:53 UTC  CROP  P08 P08_c01.jpg scan_box=535,685,969,798 size=700x182
2026-12-03 15:53:54 UTC  CROP  P09 P09_c01.jpg scan_box=826,785,908,853 size=700x580
2026-12-03 15:53:54 UTC  CROP  P11 P11_c01.jpg scan_box=802,909,1324,1178 size=700x361
2026-12-03 15:53:55 UTC  CROP  P12 P12_c01.jpg scan_box=1049,1267,1255,1344 size=700x262
2026-12-03 15:53:55 UTC  CROP  P13 P13_c01.jpg scan_box=910,1351,1162,1439 size=700x244
2026-12-03 15:53:56 UTC  CROP  P14 P14_c01.jpg scan_box=1273,1433,1473,1534 size=700x354
2026-12-03 15:53:56 UTC  CROP  P15 P15_c01.jpg scan_box=1071,1574,1236,1674 size=700x424
2026-12-03 15:53:57 UTC  CROP  P22 P22_c01.jpg scan_box=786,2060,1075,2132 size=700x174
2026-12-03 15:53:57 UTC  CROP  P23 P23_c01.jpg scan_box=593,2135,829,2227 size=700x273
2026-12-03 15:54:49 UTC  CROP  P08 P08_c02.jpg scan_box=871,666,956,756 size=661x700
2026-12-03 15:54:50 UTC  CROP  P11 P11_c02.jpg scan_box=1187,970,1310,1052 size=700x467
2026-12-03 15:54:50 UTC  CROP  P13 P13_c02.jpg scan_box=1302,1330,1480,1417 size=700x342
2026-12-03 15:54:51 UTC  CROP  P23 P23_c02.jpg scan_box=378,2083,619,2180 size=700x282
2026-12-03 15:55:27 UTC  READINGS  places=12 letters=12 seen_sha256=43b31eeb8d1d30ffae4d3b57dfa6b8f6b361ea091e1c09bf1e7ec8b1412adbec
2026-12-03 15:57:40 UTC  APPLY  places=12 changed=10 page_sha256=c91b9fa04d93cd4b63338e428748fc2b995fe53442c668d78de1ba5c83f91efd answers_sha256=a67becb0ab59d8d50cf1d16af759ae710afe621351312c01af2e901e388726bb unknown_commands=0
2026-12-03 15:57:40 UTC  DONE  all conditions hold
```
