# How the run worked: P78_11_78_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_11_78_055

Page: cote 78, scan 55. Written by tools/done.py from out/progress.log, 2026-12-01 18:43:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 24 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

24 places listed.

| by choice | places |
|---|---|
| a letter | 20 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 19 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:38:18 UTC  PLACES  places=24 pictures=4 his=0 placed_by_map=29
2026-12-01 18:39:05 UTC  CROP  P01 P01_c01.jpg scan_box=262,57,379,144 size=700x521
2026-12-01 18:39:05 UTC  CROP  P02 P02_c01.jpg scan_box=348,171,479,238 size=700x358
2026-12-01 18:39:06 UTC  CROP  P03 P03_c01.jpg scan_box=1120,143,1181,195 size=700x597
2026-12-01 18:39:06 UTC  CROP  P04 P04_c01.jpg scan_box=1192,157,1268,209 size=700x479
2026-12-01 18:39:06 UTC  CROP  P06 P06_c01.jpg scan_box=1359,146,1443,206 size=700x500
2026-12-01 18:39:07 UTC  CROP  P08 P08_c01.jpg scan_box=1342,530,1438,605 size=700x547
2026-12-01 18:39:07 UTC  CROP  P09 P09_c01.jpg scan_box=284,737,502,845 size=700x347
2026-12-01 18:39:07 UTC  CROP  P11 P11_c01.jpg scan_box=638,855,964,946 size=700x195
2026-12-01 18:39:08 UTC  CROP  P13 P13_c01.jpg scan_box=626,971,964,1059 size=700x182
2026-12-01 18:39:08 UTC  CROP  P14 P14_c01.jpg scan_box=446,1185,624,1277 size=700x362
2026-12-01 18:39:08 UTC  CROP  P15 P15_c01.jpg scan_box=199,1305,297,1445 size=490x700
2026-12-01 18:39:08 UTC  CROP  P15 P15_c02.jpg scan_box=1300,1295,1567,1434 size=700x364
2026-12-01 18:39:09 UTC  CROP  P16 P16_c01.jpg scan_box=372,1488,472,1587 size=700x693
2026-12-01 18:39:09 UTC  CROP  P17 P17_c01.jpg scan_box=493,1640,585,1720 size=700x609
2026-12-01 18:39:10 UTC  CROP  P17 P17_c02.jpg scan_box=660,1620,1071,1729 size=700x186
2026-12-01 18:39:10 UTC  CROP  P17 P17_c03.jpg scan_box=1194,1618,1586,1720 size=700x182
2026-12-01 18:39:11 UTC  CROP  P19 P19_c01.jpg scan_box=1085,1733,1292,1821 size=700x298
2026-12-01 18:39:11 UTC  CROP  P22 P22_c01.jpg scan_box=431,2081,622,2187 size=700x388
2026-12-01 18:39:11 UTC  CROP  P26 P26_c01.jpg scan_box=915,2190,1055,2266 size=700x380
2026-12-01 18:39:12 UTC  CROP  P28 P28_c01.jpg scan_box=938,2232,1153,2340 size=700x352
2026-12-01 18:39:12 UTC  CROP  P29 P29_c01.jpg scan_box=1184,2251,1422,2340 size=700x262
2026-12-01 18:40:26 UTC  CROP  P17 P17_c04.jpg scan_box=1189,1652,1280,1726 size=700x569
2026-12-01 18:40:26 UTC  CROP  P18 P18_c01.jpg scan_box=233,1734,403,1833 size=700x408
2026-12-01 18:40:27 UTC  CROP  P25 P25_c01.jpg scan_box=456,2198,584,2266 size=700x372
2026-12-01 18:40:27 UTC  CROP  P27 P27_c01.jpg scan_box=1235,2203,1361,2268 size=700x361
2026-12-01 18:40:27 UTC  CROP  P08 P08_c02.jpg scan_box=181,467,354,522 size=700x223
2026-12-01 18:41:10 UTC  READINGS  places=24 letters=46 seen_sha256=f5aaf93c561b3c9febca85e8d841c9899ca8b3e9ac62c719831b924ce5c4b496
2026-12-01 18:42:04 UTC  CROP  P15 P15_c03.jpg scan_box=1084,1286,1199,1361 size=700x457
2026-12-01 18:42:05 UTC  CROP  P15 P15_c04.jpg scan_box=1443,1286,1519,1360 size=700x682
2026-12-01 18:43:29 UTC  APPLY  places=24 changed=6 page_sha256=0cfd636630468500d6523a30e660f094f7df99e3d23f3a1e39d8882c3d46d88d answers_sha256=5474e813757ccf1a8c8cef415121c2e2e572bebd70a06574fb398fafcfb757f9 unknown_commands=0
2026-12-01 18:43:29 UTC  DONE  all conditions hold
```
