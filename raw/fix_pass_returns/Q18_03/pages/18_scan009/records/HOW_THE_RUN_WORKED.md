# How the run worked: Q18_03_18_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_03_18_009

Page: cote 18, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 09:43:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:04:07 UTC  PLACES  places=15 pictures=2 his=0 placed_by_map=14
2026-12-02 09:05:19 UTC  CROP  P01 P01_c01.jpg scan_box=518,195,668,268 size=700x341
2026-12-02 09:05:20 UTC  CROP  P02 P02_c01.jpg scan_box=1249,233,1369,289 size=700x327
2026-12-02 09:05:20 UTC  CROP  P03 P03_c01.jpg scan_box=302,349,453,450 size=700x468
2026-12-02 09:05:21 UTC  CROP  P04 P04_c01.jpg scan_box=445,403,519,464 size=700x577
2026-12-02 09:05:21 UTC  CROP  P05 P05_c01.jpg scan_box=664,372,737,419 size=700x451
2026-12-02 09:05:22 UTC  CROP  P06 P06_c01.jpg scan_box=773,361,855,418 size=700x487
2026-12-02 09:05:22 UTC  CROP  P07 P07_c01.jpg scan_box=879,336,1385,417 size=700x112
2026-12-02 09:05:22 UTC  CROP  P08 P08_c01.jpg scan_box=1480,340,1561,393 size=700x458
2026-12-02 09:05:23 UTC  CROP  P09 P09_c01.jpg scan_box=1560,328,1628,406 size=610x700
2026-12-02 09:05:23 UTC  CROP  P10 P10_c01.jpg scan_box=745,438,858,513 size=700x465
2026-12-02 09:05:24 UTC  CROP  P10 P10_c02.jpg scan_box=762,510,866,568 size=700x390
2026-12-02 09:05:24 UTC  CROP  P11 P11_c01.jpg scan_box=601,664,953,761 size=700x193
2026-12-02 09:05:24 UTC  CROP  P11 P11_c02.jpg scan_box=1027,634,1442,722 size=700x148
2026-12-02 09:05:25 UTC  CROP  P12 P12_c01.jpg scan_box=1226,728,1521,801 size=700x173
2026-12-02 09:05:25 UTC  CROP  P13 P13_c01.jpg scan_box=961,831,1053,889 size=700x441
2026-12-02 09:05:26 UTC  CROP  P14 P14_c01.jpg scan_box=847,972,1004,1042 size=700x312
2026-12-02 09:05:26 UTC  CROP  P14 P14_c02.jpg scan_box=872,1069,987,1119 size=700x304
2026-12-02 09:05:26 UTC  CROP  P15 P15_c01.jpg scan_box=517,246,756,311 size=700x190 on=G01
2026-12-02 09:06:25 UTC  READINGS  places=15 letters=29 seen_sha256=f0d106370f55d4593af2a3ca32a763dd59ef5b5e40b8c65d542c83407c7eeb68
2026-12-02 09:07:22 UTC  CROP  P10 P10_c03.jpg scan_box=295,623,787,702 size=700x112 on=G01
2026-12-02 09:07:22 UTC  CROP  P14 P14_c03.jpg scan_box=555,1007,835,1142 size=700x338 on=G02
2026-12-02 09:09:47 UTC  APPLY  places=15 changed=8 page_sha256=8428e70d3440f124542e113355f68426198e7de01562a886b9da38f51c689cf7 answers_sha256=3c74bedd8eea91fcf29bc31b0b4165ec904bb73d773984a23d1b2d38f11f6bd1 unknown_commands=0
2026-12-02 09:09:47 UTC  DONE  all conditions hold
2026-12-02 09:43:44 UTC  DONE  all conditions hold
```
