# How the run worked: Q142s_10_142_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_10_142_075

Page: cote 142, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 16:05:36 UTC.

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
| a letter | 1 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:55 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=19
2026-12-02 15:58:19 UTC  CROP  P03 P03_c01.jpg scan_box=1241,250,1663,351 size=700x168
2026-12-02 15:58:19 UTC  CROP  P04 P04_c01.jpg scan_box=582,449,1056,567 size=700x174
2026-12-02 15:58:19 UTC  CROP  P04 P04_c02.jpg scan_box=1146,419,1663,550 size=700x177
2026-12-02 15:58:19 UTC  CROP  P07 P07_c01.jpg scan_box=991,681,1264,776 size=700x244
2026-12-02 15:58:20 UTC  CROP  P08 P08_c01.jpg scan_box=602,807,1084,904 size=700x141
2026-12-02 15:58:20 UTC  CROP  P09 P09_c01.jpg scan_box=629,874,987,996 size=700x239
2026-12-02 15:58:20 UTC  CROP  X01 X01_c01.jpg scan_box=1063,1053,1180,1135 size=700x491 on=G03
2026-12-02 15:58:20 UTC  CROP  P12 P12_c01.jpg scan_box=512,1481,1098,1601 size=700x143
2026-12-02 15:58:20 UTC  CROP  P14 P14_c01.jpg scan_box=840,1580,1156,1698 size=700x261
2026-12-02 15:58:20 UTC  CROP  P14 P14_c02.jpg scan_box=535,1590,829,1714 size=700x295
2026-12-02 15:58:21 UTC  CROP  P15 P15_c01.jpg scan_box=609,1743,1243,1913 size=700x188
2026-12-02 15:58:21 UTC  CROP  P17 P17_c01.jpg scan_box=739,2120,1549,2199 size=700x68
2026-12-02 15:58:21 UTC  CROP  P19 P19_c01.jpg scan_box=652,2228,1254,2296 size=700x79
2026-12-02 16:00:42 UTC  READINGS  places=11 letters=12 seen_sha256=faf85c8814fdf02ca8b46cf67582fff18f1fd29d345c9354acd3ecb4763c110c
2026-12-02 16:03:07 UTC  CROP  P04 P04_c03.jpg scan_box=896,139,1076,207 size=700x264 on=G01
2026-12-02 16:03:07 UTC  CROP  P15 P15_c02.jpg scan_box=916,1771,1033,1874 size=700x616
2026-12-02 16:05:36 UTC  APPLY  places=11 changed=10 page_sha256=cd8ff5783e4459d6564f6d6c875e349110b1abe5523987094800add4bbba257e answers_sha256=a53f970ed9f703fcb72080b3668b2f9c69e9aa70589e19590b938f2b90df58c0 unknown_commands=0
2026-12-02 16:05:36 UTC  DONE  all conditions hold
```
