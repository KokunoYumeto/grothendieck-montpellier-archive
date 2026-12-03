# How the run worked: Q57_38_57_286

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_38_57_286

Page: cote 57, scan 286. Written by tools/done.py from out/progress.log, 2026-12-03 20:48:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:46:09 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=18
2026-12-03 20:46:22 UTC  CROP  P02 P02_c01.jpg scan_box=584,186,866,276 size=700x223
2026-12-03 20:46:22 UTC  CROP  P03 P03_c01.jpg scan_box=1414,211,1539,281 size=700x392
2026-12-03 20:46:22 UTC  CROP  P05 P05_c01.jpg scan_box=1067,361,1206,453 size=700x463
2026-12-03 20:46:23 UTC  CROP  P06 P06_c01.jpg scan_box=454,614,796,709 size=700x194
2026-12-03 20:46:23 UTC  CROP  P06 P06_c02.jpg scan_box=802,614,1114,737 size=700x276
2026-12-03 20:46:23 UTC  CROP  P06 P06_c03.jpg scan_box=1149,629,1662,753 size=700x169
2026-12-03 20:46:23 UTC  CROP  P07 P07_c01.jpg scan_box=469,909,907,1036 size=700x203
2026-12-03 20:46:23 UTC  CROP  P07 P07_c02.jpg scan_box=904,934,1331,1039 size=700x172
2026-12-03 20:46:23 UTC  CROP  P07 P07_c03.jpg scan_box=1317,929,1661,1046 size=700x238
2026-12-03 20:46:23 UTC  CROP  P08 P08_c01.jpg scan_box=428,1061,576,1132 size=700x336
2026-12-03 20:46:23 UTC  CROP  P10 P10_c01.jpg scan_box=1017,1027,1649,1132 size=700x116
2026-12-03 20:46:23 UTC  CROP  P13 P13_c01.jpg scan_box=917,1331,1344,1461 size=700x213
2026-12-03 20:46:23 UTC  CROP  P13 P13_c02.jpg scan_box=1344,1340,1642,1474 size=700x315
2026-12-03 20:46:34 UTC  CROP  P04 P04_c01.jpg scan_box=267,363,465,443 size=700x283
2026-12-03 20:46:34 UTC  CROP  P12 P12_c01.jpg scan_box=1063,1155,1319,1255 size=700x273
2026-12-03 20:46:34 UTC  CROP  P14 P14_c01.jpg scan_box=490,1549,1101,1710 size=700x184
2026-12-03 20:46:34 UTC  CROP  P14 P14_c02.jpg scan_box=1083,1546,1335,1704 size=700x439
2026-12-03 20:46:34 UTC  CROP  P14 P14_c03.jpg scan_box=651,1697,1254,1843 size=700x169
2026-12-03 20:46:34 UTC  CROP  P15 P15_c01.jpg scan_box=1496,1696,1634,1883 size=517x700
2026-12-03 20:46:35 UTC  CROP  P16 P16_c01.jpg scan_box=373,1939,487,2007 size=700x418
2026-12-03 20:46:35 UTC  CROP  P17 P17_c01.jpg scan_box=472,1919,719,2002 size=700x235
2026-12-03 20:46:35 UTC  CROP  P18 P18_c01.jpg scan_box=1097,1958,1396,2066 size=700x253
2026-12-03 20:46:35 UTC  CROP  P19 P19_c01.jpg scan_box=22,658,309,925 size=700x651
2026-12-03 20:46:35 UTC  CROP  P21 P21_c01.jpg scan_box=1123,715,1630,929 size=700x295
2026-12-03 20:46:35 UTC  CROP  P22 P22_c01.jpg scan_box=179,1533,488,1808 size=700x623
2026-12-03 20:47:02 UTC  READINGS  places=19 letters=37 seen_sha256=a6ece86af01160b5e6a39542bd27010d9b700fd6c1d2e0910e25a1f9563c5006
2026-12-03 20:47:54 UTC  APPLY  places=19 changed=8 page_sha256=3f8b94d77e223a0f3e6b3957656fe806fa7fe381387b126839eee5d2e703decb answers_sha256=14cb1ff45e10bc3fffe3b3ea5d6cc40705bc6880001ca8e7a38193fac649505b unknown_commands=0
2026-12-03 20:47:54 UTC  DONE  all conditions hold
2026-12-03 20:48:10 UTC  DONE  all conditions hold
```
