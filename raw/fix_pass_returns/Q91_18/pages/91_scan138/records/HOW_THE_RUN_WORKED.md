# How the run worked: Q91_18_91_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_18_91_138

Page: cote 91, scan 138. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:24 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=13
2026-12-02 11:43:49 UTC  CROP  P02 P02_c01.jpg scan_box=369,205,650,326 size=700x301
2026-12-02 11:43:49 UTC  CROP  P02 P02_c02.jpg scan_box=1248,270,1672,467 size=700x325
2026-12-02 11:43:49 UTC  CROP  P02 P02_c03.jpg scan_box=670,197,1046,332 size=700x251
2026-12-02 11:43:50 UTC  CROP  P03 P03_c01.jpg scan_box=165,588,645,690 size=700x149 on=G02
2026-12-02 11:43:50 UTC  CROP  P03 P03_c02.jpg scan_box=357,707,760,859 size=700x264 on=G02
2026-12-02 11:43:50 UTC  CROP  P04 P04_c01.jpg scan_box=631,878,863,972 size=700x284
2026-12-02 11:43:50 UTC  CROP  P06 P06_c01.jpg scan_box=595,1093,960,1198 size=700x201
2026-12-02 11:43:50 UTC  CROP  P07 P07_c01.jpg scan_box=1320,1121,1622,1215 size=700x218 on=G04
2026-12-02 11:43:51 UTC  CROP  P09 P09_c01.jpg scan_box=716,1211,818,1293 size=700x563 on=G04
2026-12-02 11:43:51 UTC  CROP  P10 P10_c01.jpg scan_box=835,1211,1126,1315 size=700x250 on=G04
2026-12-02 11:43:51 UTC  CROP  P11 P11_c01.jpg scan_box=288,1447,370,1503 size=700x478
2026-12-02 11:43:52 UTC  CROP  P12 P12_c01.jpg scan_box=965,1412,1210,1563 size=700x431 on=G05
2026-12-02 11:43:52 UTC  CROP  P12 P12_c02.jpg scan_box=1226,1408,1644,1557 size=700x250 on=G05
2026-12-02 11:43:52 UTC  CROP  P13 P13_c01.jpg scan_box=569,1663,872,1746 size=700x192 on=G06
2026-12-02 11:43:52 UTC  CROP  P14 P14_c01.jpg scan_box=1147,1638,1292,1716 size=700x377 on=G06
2026-12-02 11:43:53 UTC  CROP  P23 P23_c01.jpg scan_box=1049,1682,1133,1764 size=700x683 on=G06
2026-12-02 11:43:53 UTC  CROP  P24 P24_c01.jpg scan_box=1046,1774,1116,1854 size=612x700 on=G06
2026-12-02 11:43:53 UTC  CROP  P25 P25_c01.jpg scan_box=1057,2051,1137,2128 size=700x674
2026-12-02 11:44:51 UTC  CROP  P16 P16_c01.jpg scan_box=1105,1729,1272,1848 size=700x499 on=G06
2026-12-02 11:44:51 UTC  CROP  P18 P18_c01.jpg scan_box=1098,1840,1249,1976 size=700x630 on=G06
2026-12-02 11:44:51 UTC  CROP  P21 P21_c01.jpg scan_box=1147,1997,1312,2068 size=700x301
2026-12-02 11:44:51 UTC  CROP  X01 X01_c01.jpg scan_box=381,83,553,162 size=700x322 on=G01
2026-12-02 11:45:52 UTC  READINGS  places=17 letters=33 seen_sha256=37a4e756ae3cbc347c02ad8ffcecaa8116cb2587040d414c87a34a7edaee7b37
2026-12-02 11:49:59 UTC  APPLY  places=17 changed=9 page_sha256=aca313446be404a34f1d1a71404dbc57d1bdb7c2b47fb964cf9afb475931be72 answers_sha256=38aee04f141edbbf626926a51eb257b35cd5de8e0e0c3cbc8e1b9edc10890cf0 unknown_commands=0
2026-12-02 11:49:59 UTC  DONE  all conditions hold
2026-12-02 12:13:39 UTC  DONE  all conditions hold
```
