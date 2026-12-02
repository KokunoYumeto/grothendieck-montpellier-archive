# How the run worked: Q126_05_126_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_05_126_030

Page: cote 126, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 09:16:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 11 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 8 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:01:26 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=34
2026-12-02 09:03:51 UTC  CROP  P01 P01_c01.jpg scan_box=1028,112,1142,180 size=700x418
2026-12-02 09:03:51 UTC  CROP  P02 P02_c01.jpg scan_box=301,221,373,279 size=700x564
2026-12-02 09:03:51 UTC  CROP  P02 P02_c02.jpg scan_box=492,193,755,285 size=700x245
2026-12-02 09:03:52 UTC  CROP  P04 P04_c01.jpg scan_box=595,454,766,537 size=700x340
2026-12-02 09:03:52 UTC  CROP  P05 P05_c01.jpg scan_box=1128,458,1217,531 size=700x574
2026-12-02 09:03:52 UTC  CROP  P06 P06_c01.jpg scan_box=512,520,793,624 size=700x259
2026-12-02 09:03:52 UTC  CROP  P06 P06_c02.jpg scan_box=1072,543,1170,610 size=700x479
2026-12-02 09:03:52 UTC  CROP  P07 P07_c01.jpg scan_box=881,654,1133,729 size=700x208
2026-12-02 09:03:52 UTC  CROP  P10 P10_c01.jpg scan_box=890,745,973,824 size=700x666
2026-12-02 09:03:52 UTC  CROP  P13 P13_c01.jpg scan_box=558,1008,784,1085 size=700x238
2026-12-02 09:03:53 UTC  CROP  P14 P14_c01.jpg scan_box=925,1014,1021,1073 size=700x430
2026-12-02 09:03:53 UTC  CROP  P16 P16_c01.jpg scan_box=363,1126,612,1194 size=700x191
2026-12-02 09:03:53 UTC  CROP  P17 P17_c01.jpg scan_box=777,1080,1590,1186 size=700x91
2026-12-02 09:03:53 UTC  CROP  P19 P19_c01.jpg scan_box=952,1197,1119,1270 size=700x306
2026-12-02 09:03:53 UTC  CROP  P20 P20_c01.jpg scan_box=1314,1305,1615,1378 size=700x170
2026-12-02 09:03:53 UTC  CROP  P21 P21_c01.jpg scan_box=529,1399,1093,1472 size=700x91
2026-12-02 09:03:54 UTC  CROP  P22 P22_c01.jpg scan_box=819,1814,1022,1877 size=700x217
2026-12-02 09:03:54 UTC  CROP  P25 P25_c01.jpg scan_box=766,1896,951,1957 size=700x231
2026-12-02 09:03:54 UTC  CROP  P28 P28_c01.jpg scan_box=1262,1990,1429,2065 size=700x314
2026-12-02 09:03:54 UTC  CROP  P29 P29_c01.jpg scan_box=724,2034,1323,2121 size=700x102
2026-12-02 09:03:54 UTC  CROP  P30 P30_c01.jpg scan_box=885,2099,1127,2185 size=700x249
2026-12-02 09:03:54 UTC  CROP  P31 P31_c01.jpg scan_box=1183,2101,1438,2170 size=700x189
2026-12-02 09:03:54 UTC  CROP  P33 P33_c01.jpg scan_box=1351,2179,1621,2242 size=700x163
2026-12-02 09:03:55 UTC  CROP  P34 P34_c01.jpg scan_box=1431,2110,1772,2239 size=700x265 on=page.jpg
2026-12-02 09:03:55 UTC  CROP  P35 P35_c01.jpg scan_box=197,1224,360,1340 size=700x498 on=G03
2026-12-02 09:06:04 UTC  READINGS  places=24 letters=46 seen_sha256=86c976f2a4c280ed4b052e3ae66c5c266de3e47f942d8e7151458d628ed4ebdc
2026-12-02 09:07:42 UTC  CROP  P21 P21_c02.jpg scan_box=615,1407,906,1470 size=700x152
2026-12-02 09:07:42 UTC  CROP  P29 P29_c02.jpg scan_box=1007,2034,1086,2084 size=700x443
2026-12-02 09:09:29 UTC  APPLY  places=24 changed=14 page_sha256=4c561026a0cf618fc3285b7c8575b3fede9abe71fee270a73d127e186d4986c9 answers_sha256=4a5f53572b16cbc2083085ba15db1a9ea5f19d9634a83f0d985d574ed6ebcd25 unknown_commands=0
2026-12-02 09:09:29 UTC  DONE  all conditions hold
2026-12-02 09:16:50 UTC  DONE  all conditions hold
```
