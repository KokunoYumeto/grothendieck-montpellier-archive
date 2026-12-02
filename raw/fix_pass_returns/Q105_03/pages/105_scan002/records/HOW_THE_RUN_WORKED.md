# How the run worked: Q105_03_105_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_03_105_002

Page: cote 105, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 10 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 6 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 10 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:23:30 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=29
2026-12-02 11:24:58 UTC  CROP  P01 P01_c01.jpg scan_box=23,90,164,167 size=700x382
2026-12-02 11:24:58 UTC  CROP  P02 P02_c01.jpg scan_box=258,181,412,276 size=700x432
2026-12-02 11:24:58 UTC  CROP  P03 P03_c01.jpg scan_box=177,275,479,376 size=700x234
2026-12-02 11:24:59 UTC  CROP  P03 P03_c02.jpg scan_box=154,472,491,601 size=700x268
2026-12-02 11:24:59 UTC  CROP  P04 P04_c01.jpg scan_box=896,221,1452,331 size=700x138
2026-12-02 11:24:59 UTC  CROP  P05 P05_c01.jpg scan_box=1187,566,1438,725 size=700x443
2026-12-02 11:24:59 UTC  CROP  P06 P06_c01.jpg scan_box=467,707,576,806 size=700x636
2026-12-02 11:24:59 UTC  CROP  P07 P07_c01.jpg scan_box=177,997,504,1071 size=700x158
2026-12-02 11:24:59 UTC  CROP  P08 P08_c01.jpg scan_box=1061,946,1473,1035 size=700x151
2026-12-02 11:25:00 UTC  CROP  P09 P09_c01.jpg scan_box=561,1049,987,1155 size=700x174
2026-12-02 11:25:00 UTC  CROP  P11 P11_c01.jpg scan_box=365,1320,593,1400 size=700x246
2026-12-02 11:25:00 UTC  CROP  P12 P12_c01.jpg scan_box=1119,1365,1272,1442 size=700x352
2026-12-02 11:25:00 UTC  CROP  P15 P15_c01.jpg scan_box=165,1674,371,1738 size=700x217
2026-12-02 11:25:00 UTC  CROP  P16 P16_c01.jpg scan_box=469,1643,563,1717 size=700x551
2026-12-02 11:25:00 UTC  CROP  P17 P17_c01.jpg scan_box=208,1650,1380,1771 size=700x72
2026-12-02 11:25:01 UTC  CROP  P18 P18_c01.jpg scan_box=164,1752,337,1813 size=700x247
2026-12-02 11:25:01 UTC  CROP  P19 P19_c01.jpg scan_box=542,1721,852,1791 size=700x158
2026-12-02 11:25:01 UTC  CROP  P21 P21_c01.jpg scan_box=297,1883,606,1958 size=700x170
2026-12-02 11:25:01 UTC  CROP  P22 P22_c01.jpg scan_box=336,1904,1200,2022 size=700x96
2026-12-02 11:25:01 UTC  CROP  P27 P27_c01.jpg scan_box=561,2138,984,2205 size=700x111
2026-12-02 11:25:02 UTC  CROP  P28 P28_c01.jpg scan_box=533,2135,1131,2208 size=700x85
2026-12-02 11:25:02 UTC  CROP  P30 P30_c01.jpg scan_box=44,2086,148,2201 size=633x700
2026-12-02 11:26:42 UTC  READINGS  places=21 letters=40 seen_sha256=d9a1092bfb5f7ae497096c6d201a16f2a5ecd0756c1deb0113bef763ca1bd1ea
2026-12-02 11:28:01 UTC  CROP  P21 P21_c02.jpg scan_box=844,1734,1389,1826 size=700x118
2026-12-02 11:28:01 UTC  CROP  P30 P30_c02.jpg scan_box=23,219,208,306 size=700x329 on=G01
2026-12-02 11:31:52 UTC  APPLY  places=21 changed=14 page_sha256=910c5dba5cfe395528a5f1ecf8580de543e7f6a55fa93120686c3eadc39179e7 answers_sha256=0ff5fddecd39e5d88cbfb3b770c822c20e8a5f0f7ea802774b9dc44ffa790e58 unknown_commands=0
2026-12-02 11:31:52 UTC  DONE  all conditions hold
2026-12-02 12:06:14 UTC  DONE  all conditions hold
```
