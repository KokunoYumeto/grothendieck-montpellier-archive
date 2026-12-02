# How the run worked: Q19_08_19_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_08_19_045

Page: cote 19, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:28:21 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=12
2026-12-02 12:30:06 UTC  CROP  P01 P01_c01.jpg scan_box=522,68,681,148 size=700x352
2026-12-02 12:30:07 UTC  CROP  P02 P02_c01.jpg scan_box=522,153,686,228 size=700x320
2026-12-02 12:30:07 UTC  CROP  P03 P03_c01.jpg scan_box=1277,144,1392,211 size=700x408
2026-12-02 12:30:07 UTC  CROP  P06 P06_c01.jpg scan_box=427,740,663,837 size=700x288
2026-12-02 12:30:07 UTC  CROP  P06 P06_c02.jpg scan_box=900,771,1554,869 size=700x105
2026-12-02 12:30:07 UTC  CROP  P07 P07_c01.jpg scan_box=338,949,613,1038 size=700x227
2026-12-02 12:30:07 UTC  CROP  P08 P08_c01.jpg scan_box=526,1219,747,1308 size=700x282
2026-12-02 12:30:08 UTC  CROP  P09 P09_c01.jpg scan_box=523,1307,750,1394 size=700x268
2026-12-02 12:30:08 UTC  CROP  P10 P10_c01.jpg scan_box=1313,1292,1438,1371 size=700x442
2026-12-02 12:30:08 UTC  CROP  P11 P11_c01.jpg scan_box=461,1609,794,1728 size=700x250
2026-12-02 12:30:08 UTC  CROP  P12 P12_c01.jpg scan_box=1371,1862,1525,1953 size=700x414
2026-12-02 12:30:08 UTC  CROP  P13 P13_c01.jpg scan_box=1525,1866,1607,1966 size=574x700
2026-12-02 12:30:08 UTC  CROP  P14 P14_c01.jpg scan_box=342,1961,506,2044 size=700x354
2026-12-02 12:30:09 UTC  CROP  P15 P15_c01.jpg scan_box=813,1961,1323,2050 size=700x122
2026-12-02 12:30:09 UTC  CROP  P13 P13_c02.jpg scan_box=682,2053,853,2130 size=700x315 on=G04
2026-12-02 12:31:28 UTC  READINGS  places=13 letters=25 seen_sha256=9295a2bac54ddb5c937e2b11794b2473d25799dcb122fc60048e0a21d0fd20c5
2026-12-02 12:34:01 UTC  CROP  P15 P15_c02.jpg scan_box=812,1957,995,2039 size=700x314
2026-12-02 12:34:01 UTC  CROP  P16 P16_c01.jpg scan_box=655,2137,1189,2203 size=700x87 on=G04
2026-12-02 12:35:49 UTC  APPLY  places=13 changed=4 page_sha256=140ceebf82a723bb136a5d69160f80ba5812cc0e1d1b1e2170ba95049e1d9c1d answers_sha256=e18e51b51f12426bba1e138c014dc591ff35a92a82586874d278fe19798bd7d3 unknown_commands=0
2026-12-02 12:35:50 UTC  DONE  all conditions hold
2026-12-02 12:51:35 UTC  DONE  all conditions hold
```
