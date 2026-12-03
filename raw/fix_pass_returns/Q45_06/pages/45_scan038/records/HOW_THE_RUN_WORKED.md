# How the run worked: Q45_06_45_038

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q45_06_45_038

Page: cote 45, scan 38. Written by tools/done.py from out/progress.log, 2026-12-03 16:14:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:53 UTC  PLACES  places=17 pictures=6 his=0 placed_by_map=31
2026-12-03 15:52:41 UTC  CROP  P03 P03_c01.jpg scan_box=689,310,814,368 size=700x325
2026-12-03 15:52:42 UTC  CROP  P05 P05_c01.jpg scan_box=1317,313,1703,386 size=700x132
2026-12-03 15:52:42 UTC  CROP  P07 P07_c01.jpg scan_box=957,462,1118,533 size=700x309
2026-12-03 15:52:42 UTC  CROP  P08 P08_c01.jpg scan_box=1235,457,1520,541 size=700x206
2026-12-03 15:52:42 UTC  CROP  P09 P09_c01.jpg scan_box=1505,534,1683,605 size=700x279
2026-12-03 15:52:42 UTC  CROP  P10 P10_c01.jpg scan_box=205,596,520,738 size=700x316
2026-12-03 15:52:43 UTC  CROP  P12 P12_c01.jpg scan_box=707,674,866,741 size=700x295
2026-12-03 15:52:43 UTC  CROP  P14 P14_c01.jpg scan_box=979,779,1164,852 size=700x276
2026-12-03 15:52:43 UTC  CROP  P20 P20_c01.jpg scan_box=1159,1425,1645,1565 size=700x202
2026-12-03 15:52:43 UTC  CROP  P20 P20_c02.jpg scan_box=320,1580,681,1654 size=700x143
2026-12-03 15:52:43 UTC  CROP  P23 P23_c01.jpg scan_box=687,1656,987,1720 size=700x149
2026-12-03 15:52:44 UTC  CROP  P24 P24_c01.jpg scan_box=1260,1746,1485,1845 size=700x308
2026-12-03 15:52:44 UTC  CROP  P25 P25_c01.jpg scan_box=1041,1837,1630,1920 size=700x99
2026-12-03 15:52:44 UTC  CROP  P25 P25_c02.jpg scan_box=348,1925,530,2006 size=700x312
2026-12-03 15:52:44 UTC  CROP  P26 P26_c01.jpg scan_box=584,1920,852,1987 size=700x175
2026-12-03 15:52:44 UTC  CROP  P28 P28_c01.jpg scan_box=1351,2065,1670,2190 size=700x274
2026-12-03 15:52:45 UTC  CROP  P30 P30_c01.jpg scan_box=992,2150,1247,2219 size=700x189
2026-12-03 15:52:45 UTC  CROP  P32 P32_c01.jpg scan_box=43,915,564,1369 size=700x610 on=page.jpg
2026-12-03 15:52:45 UTC  CROP  P32 P32_c02.jpg scan_box=397,692,827,1058 size=700x596 on=page.jpg
2026-12-03 15:57:06 UTC  READINGS  places=17 letters=32 seen_sha256=e36b415432c64d4fac9e51e01decf91d614e585ee29c235f3f332ce3940708eb
2026-12-03 16:01:32 UTC  CROP  X01 X01_c01.jpg scan_box=893,1656,992,1719 size=700x445 on=G04
2026-12-03 16:07:41 UTC  APPLY  places=17 changed=9 page_sha256=6886a18a3291fc6514fa8929b89a51d1c53612b9981e53b59135f290518a7943 answers_sha256=800e0ae8cbdf6a550ec14cb3bdb92a6a3458c5c01a9416ff3b2e2ed488d05d83 unknown_commands=0
2026-12-03 16:07:41 UTC  DONE  all conditions hold
2026-12-03 16:14:53 UTC  DONE  all conditions hold
```
