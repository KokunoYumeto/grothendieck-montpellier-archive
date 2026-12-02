# How the run worked: Q58_04_58_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_04_58_059

Page: cote 58, scan 59. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:53:56 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=10
2026-12-02 12:55:25 UTC  CROP  P01 P01_c01.jpg scan_box=1128,425,1554,517 size=700x151 on=page.jpg
2026-12-02 12:55:25 UTC  CROP  P02 P02_c01.jpg scan_box=771,516,1026,593 size=700x211 on=page.jpg
2026-12-02 12:55:26 UTC  CROP  P04 P04_c01.jpg scan_box=1078,611,1337,699 size=700x238 on=page.jpg
2026-12-02 12:55:26 UTC  CROP  P05 P05_c01.jpg scan_box=896,815,1275,896 size=700x150 on=G01
2026-12-02 12:55:26 UTC  CROP  P06 P06_c01.jpg scan_box=132,1044,258,1147 size=700x572 on=page.jpg
2026-12-02 12:55:26 UTC  CROP  P07 P07_c01.jpg scan_box=308,1150,504,1233 size=700x296 on=G02
2026-12-02 12:55:27 UTC  CROP  P09 P09_c01.jpg scan_box=722,1254,981,1330 size=700x205 on=G02
2026-12-02 12:55:27 UTC  CROP  P10 P10_c01.jpg scan_box=329,1343,540,1418 size=700x249
2026-12-02 12:55:27 UTC  CROP  P11 P11_c01.jpg scan_box=155,1641,290,1788 size=643x700
2026-12-02 12:55:27 UTC  CROP  P12 P12_c01.jpg scan_box=405,1544,615,1627 size=700x277
2026-12-02 12:55:27 UTC  CROP  P12 P12_c02.jpg scan_box=1144,1677,1486,1765 size=700x180
2026-12-02 12:55:28 UTC  CROP  P13 P13_c01.jpg scan_box=711,1997,1074,2086 size=700x172
2026-12-02 12:55:28 UTC  CROP  P14 P14_c01.jpg scan_box=196,1665,279,1764 size=587x700
2026-12-02 12:56:39 UTC  READINGS  places=12 letters=23 seen_sha256=774350273ae1f44ae8794bce05fa9e23b9ee6b2e0bf17e8e28aef340ba2b27e3
2026-12-02 12:57:55 UTC  CROP  P12 P12_c03.jpg scan_box=439,2003,749,2082 size=700x178
2026-12-02 12:57:56 UTC  CROP  P12 P12_c04.jpg scan_box=949,1532,1589,1620 size=700x96
2026-12-02 12:57:56 UTC  CROP  P12 P12_c05.jpg scan_box=408,1686,589,1788 size=700x394
2026-12-02 12:58:56 UTC  CROP  P12 P12_c06.jpg scan_box=863,2003,941,2079 size=700x682
2026-12-02 13:00:20 UTC  APPLY  places=12 changed=5 page_sha256=bf56356306f39e2fa82f6ec8202564e7412b20f64ecffbd55e62a28ce0066e48 answers_sha256=96e008814195eabe6258a36f5463231fcc54f42b62ce77f8bba3d34178551d1e unknown_commands=0
2026-12-02 13:00:21 UTC  DONE  all conditions hold
2026-12-02 13:27:34 UTC  DONE  all conditions hold
2026-12-02 13:29:16 UTC  DONE  all conditions hold
```
