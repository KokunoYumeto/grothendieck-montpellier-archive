# How the run worked: Q93_26_93_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_26_93_089

Page: cote 93, scan 89. Written by tools/done.py from out/progress.log, 2026-12-02 09:06:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:33 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=20
2026-12-02 08:30:20 UTC  CROP  P01 P01_c01.jpg scan_box=227,66,459,149 size=700x250
2026-12-02 08:30:20 UTC  CROP  P02 P02_c01.jpg scan_box=865,140,1081,204 size=700x207
2026-12-02 08:30:21 UTC  CROP  P03 P03_c01.jpg scan_box=1135,77,1349,202 size=700x409
2026-12-02 08:30:21 UTC  CROP  P04 P04_c01.jpg scan_box=493,196,593,320 size=565x700
2026-12-02 08:30:21 UTC  CROP  P04 P04_c02.jpg scan_box=640,196,738,262 size=700x471
2026-12-02 08:30:21 UTC  CROP  P07 P07_c01.jpg scan_box=267,488,632,544 size=700x107
2026-12-02 08:30:21 UTC  CROP  P08 P08_c01.jpg scan_box=270,544,607,604 size=700x125
2026-12-02 08:30:21 UTC  CROP  P10 P10_c01.jpg scan_box=264,678,665,740 size=700x108
2026-12-02 08:30:21 UTC  CROP  P11 P11_c01.jpg scan_box=661,726,837,815 size=700x354
2026-12-02 08:30:22 UTC  CROP  P13 P13_c01.jpg scan_box=407,948,874,1065 size=700x175
2026-12-02 08:30:22 UTC  CROP  P13 P13_c02.jpg scan_box=924,912,1368,1021 size=700x172
2026-12-02 08:30:22 UTC  CROP  P14 P14_c01.jpg scan_box=369,1346,775,1438 size=700x159
2026-12-02 08:30:22 UTC  CROP  P15 P15_c01.jpg scan_box=386,1539,543,1624 size=700x379
2026-12-02 08:30:22 UTC  CROP  P15 P15_c02.jpg scan_box=539,1562,747,1629 size=700x225
2026-12-02 08:30:22 UTC  CROP  P16 P16_c01.jpg scan_box=546,1635,879,1706 size=700x149
2026-12-02 08:30:22 UTC  CROP  P16 P16_c02.jpg scan_box=560,1699,954,1801 size=700x181
2026-12-02 08:30:23 UTC  CROP  P17 P17_c01.jpg scan_box=1144,1794,1256,1892 size=700x612
2026-12-02 08:30:23 UTC  CROP  P19 P19_c01.jpg scan_box=461,1866,544,1918 size=700x439
2026-12-02 08:30:23 UTC  CROP  P20 P20_c01.jpg scan_box=287,1918,429,2007 size=700x439
2026-12-02 08:30:23 UTC  CROP  P20 P20_c02.jpg scan_box=780,1893,1292,1984 size=700x124
2026-12-02 08:30:53 UTC  CROP  P13 P13_c03.jpg scan_box=531,1014,796,1140 size=700x333
2026-12-02 08:30:53 UTC  CROP  P13 P13_c04.jpg scan_box=1038,1002,1342,1134 size=700x304
2026-12-02 08:31:48 UTC  READINGS  places=15 letters=29 seen_sha256=ac8f194215ed9f6d39b478a2f9f9a43201d02a2b31b69f49b37c8e4d2f907162
2026-12-02 08:33:53 UTC  APPLY  places=15 changed=9 page_sha256=43f2886bbe9687ba3c63971db666caec46c48583e73e44b51fc40c7e59e208d1 answers_sha256=d21f8f72a9e86683b749526d367341770889c7f7e702b771205726c1f70763c9 unknown_commands=0
2026-12-02 08:33:53 UTC  DONE  all conditions hold
2026-12-02 09:02:57 UTC  DONE  all conditions hold
2026-12-02 09:06:40 UTC  DONE  all conditions hold
```
