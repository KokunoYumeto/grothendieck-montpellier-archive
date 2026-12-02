# How the run worked: Q55_03_55_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_03_55_012

Page: cote 55, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 5 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 15 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:23:50 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=26
2026-12-02 11:24:56 UTC  CROP  P01 P01_c01.jpg scan_box=256,42,594,205 size=700x338
2026-12-02 11:24:57 UTC  CROP  P02 P02_c01.jpg scan_box=655,242,767,312 size=700x438
2026-12-02 11:24:57 UTC  CROP  P04 P04_c01.jpg scan_box=484,329,896,398 size=700x117
2026-12-02 11:24:57 UTC  CROP  P05 P05_c01.jpg scan_box=1045,381,1452,466 size=700x146
2026-12-02 11:24:57 UTC  CROP  P06 P06_c01.jpg scan_box=311,555,927,621 size=700x75
2026-12-02 11:24:57 UTC  CROP  P06 P06_c02.jpg scan_box=1047,554,1703,644 size=700x96 on=page.jpg
2026-12-02 11:24:58 UTC  CROP  P09 P09_c01.jpg scan_box=1273,690,1618,781 size=700x185
2026-12-02 11:24:58 UTC  CROP  P10 P10_c01.jpg scan_box=1125,825,1270,911 size=700x415
2026-12-02 11:24:58 UTC  CROP  P11 P11_c01.jpg scan_box=723,1031,1085,1115 size=700x162
2026-12-02 11:24:58 UTC  CROP  P11 P11_c02.jpg scan_box=649,1109,1023,1202 size=700x174
2026-12-02 11:24:58 UTC  CROP  P12 P12_c01.jpg scan_box=525,1235,832,1321 size=700x196
2026-12-02 11:24:58 UTC  CROP  P13 P13_c01.jpg scan_box=509,1382,882,1470 size=700x165
2026-12-02 11:24:59 UTC  CROP  P14 P14_c01.jpg scan_box=335,1533,595,1580 size=700x127 on=G04
2026-12-02 11:24:59 UTC  CROP  P16 P16_c01.jpg scan_box=1130,1464,1229,1518 size=700x382
2026-12-02 11:24:59 UTC  CROP  P18 P18_c01.jpg scan_box=333,1579,538,1629 size=700x171
2026-12-02 11:24:59 UTC  CROP  P19 P19_c01.jpg scan_box=645,1593,782,1695 size=700x521
2026-12-02 11:24:59 UTC  CROP  P19 P19_c02.jpg scan_box=859,1602,1096,1695 size=700x275
2026-12-02 11:24:59 UTC  CROP  P21 P21_c01.jpg scan_box=319,1758,447,1828 size=700x383
2026-12-02 11:25:00 UTC  CROP  P23 P23_c01.jpg scan_box=1447,1717,1696,1778 size=700x171
2026-12-02 11:25:00 UTC  CROP  P24 P24_c01.jpg scan_box=866,1811,1157,1903 size=700x221
2026-12-02 11:25:00 UTC  CROP  P24 P24_c02.jpg scan_box=1388,1856,1516,1902 size=700x252
2026-12-02 11:25:00 UTC  CROP  P25 P25_c01.jpg scan_box=867,2028,1148,2106 size=700x194
2026-12-02 11:25:00 UTC  CROP  P26 P26_c01.jpg scan_box=1078,2121,1213,2187 size=700x342
2026-12-02 11:26:24 UTC  READINGS  places=21 letters=42 seen_sha256=7defa5ef5912d740c0d847485bc9fec33b7ae2c1ea5b317b13206d7756194561
2026-12-02 11:28:36 UTC  CROP  P06 P06_c03.jpg scan_box=1197,557,1664,637 size=700x120 on=page.jpg
2026-12-02 11:28:36 UTC  CROP  P24 P24_c03.jpg scan_box=913,1863,1055,1902 size=700x192
2026-12-02 11:31:02 UTC  APPLY  places=21 changed=7 page_sha256=61d664600a8c4c9f40f4fc3dfc1fea411a6820686925a68b14a8461092f4d8d2 answers_sha256=e7f546faa4fe35dae5940522a6ee49de029a1cef4bf1f10324d387b992fcc14d unknown_commands=0
2026-12-02 11:31:02 UTC  DONE  all conditions hold
2026-12-02 12:04:11 UTC  DONE  all conditions hold
```
