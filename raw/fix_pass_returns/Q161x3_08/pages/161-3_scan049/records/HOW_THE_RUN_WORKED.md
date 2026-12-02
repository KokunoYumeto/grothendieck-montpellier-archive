# How the run worked: Q161x3_08_161-3_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_08_161-3_049

Page: cote 161-3, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 08:59:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:47:13 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=35
2026-12-02 08:48:50 UTC  CROP  P02 P02_c01.jpg scan_box=955,35,1183,141 size=700x325
2026-12-02 08:48:51 UTC  CROP  P06 P06_c01.jpg scan_box=522,562,1034,672 size=700x150
2026-12-02 08:48:51 UTC  CROP  P07 P07_c01.jpg scan_box=485,656,594,718 size=700x398
2026-12-02 08:48:51 UTC  CROP  P08 P08_c01.jpg scan_box=1139,662,1373,725 size=700x188
2026-12-02 08:48:51 UTC  CROP  P10 P10_c01.jpg scan_box=465,722,962,834 size=700x158
2026-12-02 08:48:51 UTC  CROP  P11 P11_c01.jpg scan_box=1141,733,1351,824 size=700x303
2026-12-02 08:48:51 UTC  CROP  P12 P12_c01.jpg scan_box=363,836,1009,955 size=700x129
2026-12-02 08:48:52 UTC  CROP  P13 P13_c01.jpg scan_box=914,934,1549,1015 size=700x89
2026-12-02 08:48:52 UTC  CROP  P14 P14_c01.jpg scan_box=1395,1009,1584,1074 size=700x241
2026-12-02 08:48:52 UTC  CROP  P15 P15_c01.jpg scan_box=698,1168,1109,1241 size=700x124
2026-12-02 08:48:52 UTC  CROP  P17 P17_c01.jpg scan_box=1362,1149,1591,1238 size=700x272
2026-12-02 08:48:52 UTC  CROP  P18 P18_c01.jpg scan_box=656,1261,780,1336 size=700x423
2026-12-02 08:48:52 UTC  CROP  P21 P21_c01.jpg scan_box=360,1456,515,1536 size=700x361
2026-12-02 08:48:53 UTC  CROP  P22 P22_c01.jpg scan_box=997,1408,1368,1493 size=700x160
2026-12-02 08:48:53 UTC  CROP  P23 P23_c01.jpg scan_box=1458,1423,1567,1499 size=700x488
2026-12-02 08:48:53 UTC  CROP  P28 P28_c01.jpg scan_box=1443,1592,1639,1669 size=700x275
2026-12-02 08:48:53 UTC  CROP  P30 P30_c01.jpg scan_box=1425,1686,1689,1763 size=700x204
2026-12-02 08:48:53 UTC  CROP  P31 P31_c01.jpg scan_box=1520,1746,1687,1882 size=700x570
2026-12-02 08:48:53 UTC  CROP  P32 P32_c01.jpg scan_box=1567,1772,1692,1890 size=700x661
2026-12-02 08:48:53 UTC  CROP  P33 P33_c01.jpg scan_box=683,1920,909,2015 size=700x294
2026-12-02 08:48:54 UTC  CROP  P34 P34_c01.jpg scan_box=1085,2089,1559,2185 size=700x142
2026-12-02 08:48:54 UTC  CROP  P35 P35_c01.jpg scan_box=1536,2104,1679,2176 size=700x352
2026-12-02 08:49:56 UTC  CROP  P14 P14_c02.jpg scan_box=1565,1010,1668,1077 size=700x455
2026-12-02 08:49:56 UTC  CROP  P34 P34_c02.jpg scan_box=835,2051,1540,2159 size=700x107
2026-12-02 08:50:42 UTC  READINGS  places=22 letters=44 seen_sha256=7a2a4b288db5658f7fa68626a0add5b81a0db8a8b1a071b4a58671812c6fec31
2026-12-02 08:53:02 UTC  CROP  X01 X01_c01.jpg scan_box=985,1604,1127,1681 size=700x380 on=G04
2026-12-02 08:54:53 UTC  APPLY  places=22 changed=3 page_sha256=368d4d7d4600a6286fe9a2c18193f5007ead52fc5c9a000fe25d4c1870e15534 answers_sha256=6381bd02c6a2e9a9062567991b80d4c4f24a2f3905404d8ce22e8455e7071afb unknown_commands=0
2026-12-02 08:54:53 UTC  DONE  all conditions hold
2026-12-02 08:58:47 UTC  APPLY  places=22 changed=3 page_sha256=368d4d7d4600a6286fe9a2c18193f5007ead52fc5c9a000fe25d4c1870e15534 answers_sha256=791947dd6882602864e532036fb02c00a6ae7fb0e294e685015dbeca5dc44903 unknown_commands=0
2026-12-02 08:58:47 UTC  DONE  all conditions hold
2026-12-02 08:59:31 UTC  DONE  all conditions hold
```
