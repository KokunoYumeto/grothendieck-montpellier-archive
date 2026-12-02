# How the run worked: Q14_17_14_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_17_14_121

Page: cote 14, scan 121. Written by tools/done.py from out/progress.log, 2026-12-02 13:47:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:18:51 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=26
2026-12-02 13:20:40 UTC  CROP  P04 P04_c01.jpg scan_box=794,164,1039,255 size=700x260
2026-12-02 13:20:40 UTC  CROP  P05 P05_c01.jpg scan_box=1093,165,1353,250 size=700x229
2026-12-02 13:20:40 UTC  CROP  P06 P06_c01.jpg scan_box=1134,217,1477,352 size=700x276
2026-12-02 13:20:41 UTC  CROP  P07 P07_c01.jpg scan_box=272,381,603,446 size=700x137
2026-12-02 13:20:41 UTC  CROP  P08 P08_c01.jpg scan_box=456,466,664,595 size=700x434
2026-12-02 13:20:41 UTC  CROP  P10 P10_c01.jpg scan_box=815,689,935,760 size=700x414
2026-12-02 13:20:41 UTC  CROP  P12 P12_c01.jpg scan_box=610,830,695,896 size=700x544
2026-12-02 13:20:41 UTC  CROP  P13 P13_c01.jpg scan_box=1144,801,1227,873 size=700x607
2026-12-02 13:20:41 UTC  CROP  P14 P14_c01.jpg scan_box=575,926,728,1007 size=700x371
2026-12-02 13:20:42 UTC  CROP  P15 P15_c01.jpg scan_box=942,882,1364,987 size=700x174
2026-12-02 13:20:42 UTC  CROP  P16 P16_c01.jpg scan_box=281,1020,540,1150 size=700x351
2026-12-02 13:20:42 UTC  CROP  P17 P17_c01.jpg scan_box=998,997,1482,1100 size=700x149
2026-12-02 13:20:42 UTC  CROP  P18 P18_c01.jpg scan_box=270,1144,478,1249 size=700x353
2026-12-02 13:20:42 UTC  CROP  P19 P19_c01.jpg scan_box=1253,1106,1386,1186 size=700x421
2026-12-02 13:20:43 UTC  CROP  P20 P20_c01.jpg scan_box=589,1275,1058,1443 size=700x251
2026-12-02 13:20:43 UTC  CROP  P20 P20_c02.jpg scan_box=789,1415,1322,1507 size=700x121
2026-12-02 13:20:43 UTC  CROP  P21 P21_c01.jpg scan_box=312,1559,592,1666 size=700x268
2026-12-02 13:20:43 UTC  CROP  P23 P23_c01.jpg scan_box=995,1501,1407,1603 size=700x173
2026-12-02 13:20:43 UTC  CROP  P23 P23_c02.jpg scan_box=1410,1477,1644,1581 size=700x311
2026-12-02 13:20:43 UTC  CROP  P25 P25_c01.jpg scan_box=1070,1705,1635,1824 size=700x147
2026-12-02 13:24:19 UTC  CROP  P19 P19_c02.jpg scan_box=1150,1101,1367,1193 size=700x297
2026-12-02 13:24:19 UTC  CROP  P21 P21_c02.jpg scan_box=583,1497,765,1596 size=700x381
2026-12-02 13:25:03 UTC  READINGS  places=18 letters=36 seen_sha256=7e85548e5f651cb628a766ede965bada47a490cf146a7c1c686871b9b0c499ee
2026-12-02 13:27:46 UTC  CROP  X01 X01_c01.jpg scan_box=655,1487,961,1605 size=700x270 on=G04
2026-12-02 13:35:58 UTC  APPLY  places=18 changed=6 page_sha256=0b8b18358ef7702f9fcdb95bc6988e4c39739b9a1154a06d05a3d4f9b5dc01c1 answers_sha256=056fe7e8d745aaa09a7d20d2ba1b1302f9c4857b54447d8499226e028e8f2150 unknown_commands=0
2026-12-02 13:35:58 UTC  DONE  all conditions hold
2026-12-02 13:47:56 UTC  DONE  all conditions hold
```
