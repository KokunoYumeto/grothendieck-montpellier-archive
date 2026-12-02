# How the run worked: Q114_01_114_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q114_01_114_004

Page: cote 114, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 09:52:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:12:05 UTC  PLACES  places=16 pictures=8 his=0 placed_by_map=28
2026-12-02 09:13:17 UTC  CROP  P01 P01_c01.jpg scan_box=825,152,944,221 size=700x406
2026-12-02 09:13:17 UTC  CROP  P03 P03_c01.jpg scan_box=770,221,880,285 size=700x407
2026-12-02 09:13:17 UTC  CROP  P03 P03_c02.jpg scan_box=942,228,1034,320 size=700x700
2026-12-02 09:13:17 UTC  CROP  P04 P04_c01.jpg scan_box=1298,337,1558,389 size=700x140
2026-12-02 09:13:17 UTC  CROP  P05 P05_c01.jpg scan_box=1227,387,1671,440 size=700x84
2026-12-02 09:13:18 UTC  CROP  P07 P07_c01.jpg scan_box=416,522,594,570 size=700x189
2026-12-02 09:13:18 UTC  CROP  P08 P08_c01.jpg scan_box=452,683,533,737 size=700x467
2026-12-02 09:13:18 UTC  CROP  P11 P11_c01.jpg scan_box=1533,919,1626,992 size=700x549
2026-12-02 09:13:18 UTC  CROP  P12 P12_c01.jpg scan_box=947,1067,1052,1114 size=700x313
2026-12-02 09:13:18 UTC  CROP  P13 P13_c01.jpg scan_box=634,1115,795,1167 size=700x226
2026-12-02 09:13:18 UTC  CROP  P14 P14_c01.jpg scan_box=574,1162,690,1222 size=700x362
2026-12-02 09:13:18 UTC  CROP  P15 P15_c01.jpg scan_box=1337,1172,1427,1226 size=700x420
2026-12-02 09:13:19 UTC  CROP  P17 P17_c01.jpg scan_box=1128,1325,1254,1374 size=700x272
2026-12-02 09:13:19 UTC  CROP  P20 P20_c01.jpg scan_box=697,1496,832,1546 size=700x259
2026-12-02 09:13:19 UTC  CROP  P22 P22_c01.jpg scan_box=737,1684,935,1740 size=700x198
2026-12-02 09:13:19 UTC  CROP  P23 P23_c01.jpg scan_box=1496,1754,1644,1807 size=700x251
2026-12-02 09:13:19 UTC  CROP  P26 P26_c01.jpg scan_box=641,1927,1051,1985 size=700x99
2026-12-02 09:13:19 UTC  CROP  X01 X01_c01.jpg scan_box=412,1444,556,1494 size=700x243 on=G05
2026-12-02 09:13:20 UTC  CROP  X02 X02_c01.jpg scan_box=696,1618,773,1677 size=700x536 on=G07
2026-12-02 09:14:23 UTC  READINGS  places=16 letters=29 seen_sha256=be6f39ea64bd5e30b7d420d8a1f27752b8c3ceba8ac76ea3bddee1c677a3e0d1
2026-12-02 09:22:35 UTC  APPLY  places=16 changed=11 page_sha256=b2d6f247526f87264e1e18f355fee9354f1d0f1a3440a4404dce0a7fda9265b2 answers_sha256=d2e1385532792e61fdfd627658542f136f986615eb90fa4edc2ced2ceb3a9df2 unknown_commands=0
2026-12-02 09:22:35 UTC  DONE  all conditions hold
2026-12-02 09:52:51 UTC  DONE  all conditions hold
```
