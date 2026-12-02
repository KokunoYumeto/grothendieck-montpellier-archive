# How the run worked: Q39_02_39_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q39_02_39_013

Page: cote 39, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 10:07:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: P05 (none (G01 x0.96)).

## The log

```
2026-12-02 09:39:18 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=35
2026-12-02 09:40:54 UTC  CROP  P08 P08_c01.jpg scan_box=867,312,1278,403 size=700x155
2026-12-02 09:40:54 UTC  CROP  P09 P09_c01.jpg scan_box=530,406,773,488 size=700x236
2026-12-02 09:40:54 UTC  CROP  P10 P10_c01.jpg scan_box=1091,487,1670,580 size=700x112
2026-12-02 09:40:54 UTC  CROP  P21 P21_c01.jpg scan_box=757,1189,1154,1269 size=700x141
2026-12-02 09:40:54 UTC  CROP  P23 P23_c01.jpg scan_box=712,1354,846,1419 size=700x340
2026-12-02 09:40:54 UTC  CROP  P24 P24_c01.jpg scan_box=286,1438,618,1531 size=700x196
2026-12-02 09:40:54 UTC  CROP  P25 P25_c01.jpg scan_box=859,1410,986,1492 size=700x452
2026-12-02 09:40:55 UTC  CROP  P28 P28_c01.jpg scan_box=1040,1563,1246,1627 size=700x217
2026-12-02 09:40:55 UTC  CROP  P29 P29_c01.jpg scan_box=1351,1534,1451,1624 size=700x630
2026-12-02 09:40:55 UTC  CROP  P32 P32_c01.jpg scan_box=290,1762,678,1866 size=700x188
2026-12-02 09:40:55 UTC  CROP  P32 P32_c02.jpg scan_box=737,1746,1059,1853 size=700x233
2026-12-02 09:40:55 UTC  CROP  P34 P34_c01.jpg scan_box=997,1813,1634,1918 size=700x115
2026-12-02 09:40:55 UTC  CROP  P35 P35_c01.jpg scan_box=992,2163,1289,2276 size=700x266
2026-12-02 09:40:55 UTC  CROP  P36 P36_c01.jpg scan_box=19,1071,231,1562 size=302x700 on=page.jpg
2026-12-02 09:40:56 UTC  CROP  P36 P36_c02.jpg scan_box=7,1510,255,2012 size=346x700 on=page.jpg
2026-12-02 09:42:25 UTC  READINGS  places=15 letters=29 seen_sha256=9995b7339e069b3db54e9e69f0867041280b00256d65459282bb924aded87f6d
2026-12-02 09:43:29 UTC  CROP  P27 P27_c01.jpg scan_box=286,1594,663,1677 size=700x154
2026-12-02 09:44:42 UTC  APPLY  places=15 changed=7 page_sha256=5a6912face4bc430b75eef4525c4ded3e3a752a569c0f142a817b205a4ff0ec8 answers_sha256=93b50d02676ee2c4e8751b5d0ad0ec07e2d45370e7e4e96f95712aab1ad899da unknown_commands=0
2026-12-02 09:44:42 UTC  DONE  all conditions hold
2026-12-02 10:07:26 UTC  DONE  all conditions hold
```
