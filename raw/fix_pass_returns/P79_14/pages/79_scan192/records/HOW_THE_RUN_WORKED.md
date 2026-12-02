# How the run worked: P79_14_79_192

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_14_79_192

Page: cote 79, scan 192. Written by tools/done.py from out/progress.log, 2026-12-02 08:33:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 7 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:14:08 UTC  PLACES  places=23 pictures=3 his=0 placed_by_map=34
2026-12-02 08:16:46 UTC  CROP  P01 P01_c01.jpg scan_box=1190,41,1369,136 size=700x372
2026-12-02 08:16:46 UTC  CROP  P02 P02_c01.jpg scan_box=729,177,972,303 size=700x363
2026-12-02 08:16:46 UTC  CROP  P06 P06_c01.jpg scan_box=732,463,845,538 size=700x465
2026-12-02 08:16:46 UTC  CROP  P07 P07_c01.jpg scan_box=1109,446,1319,520 size=700x247
2026-12-02 08:16:46 UTC  CROP  P08 P08_c01.jpg scan_box=643,537,970,619 size=700x176
2026-12-02 08:16:46 UTC  CROP  P08 P08_c02.jpg scan_box=659,604,1021,681 size=700x149
2026-12-02 08:16:47 UTC  CROP  P09 P09_c01.jpg scan_box=440,780,550,884 size=700x662
2026-12-02 08:16:47 UTC  CROP  P10 P10_c01.jpg scan_box=698,857,1065,959 size=700x195
2026-12-02 08:16:47 UTC  CROP  P10 P10_c02.jpg scan_box=1110,809,1535,936 size=700x209
2026-12-02 08:16:47 UTC  CROP  P13 P13_c01.jpg scan_box=1265,1202,1345,1301 size=566x700
2026-12-02 08:16:47 UTC  CROP  P14 P14_c01.jpg scan_box=1347,1212,1430,1294 size=700x692
2026-12-02 08:16:47 UTC  CROP  P15 P15_c01.jpg scan_box=709,1382,844,1493 size=700x576
2026-12-02 08:16:47 UTC  CROP  P16 P16_c01.jpg scan_box=814,1396,1338,1528 size=700x176
2026-12-02 08:16:48 UTC  CROP  P17 P17_c01.jpg scan_box=1423,1366,1645,1461 size=700x300
2026-12-02 08:16:48 UTC  CROP  P18 P18_c01.jpg scan_box=522,1506,1110,1654 size=700x176
2026-12-02 08:16:48 UTC  CROP  P19 P19_c01.jpg scan_box=1125,1476,1211,1572 size=627x700
2026-12-02 08:16:48 UTC  CROP  P22 P22_c01.jpg scan_box=1138,1527,1542,1657 size=700x225
2026-12-02 08:16:48 UTC  CROP  P23 P23_c01.jpg scan_box=1295,1630,1542,1762 size=700x374
2026-12-02 08:16:48 UTC  CROP  P24 P24_c01.jpg scan_box=867,1765,1048,1875 size=700x425
2026-12-02 08:16:48 UTC  CROP  P27 P27_c01.jpg scan_box=408,1924,602,2024 size=700x361
2026-12-02 08:16:49 UTC  CROP  P29 P29_c01.jpg scan_box=486,2013,692,2114 size=700x343
2026-12-02 08:16:49 UTC  CROP  P30 P30_c01.jpg scan_box=635,2055,924,2171 size=700x281
2026-12-02 08:16:49 UTC  CROP  P30 P30_c02.jpg scan_box=922,2016,1278,2151 size=700x265
2026-12-02 08:16:49 UTC  CROP  P31 P31_c01.jpg scan_box=433,2170,765,2252 size=700x173
2026-12-02 08:16:49 UTC  CROP  P34 P34_c01.jpg scan_box=690,2257,1006,2355 size=700x217
2026-12-02 08:16:49 UTC  CROP  P34 P34_c02.jpg scan_box=1049,2225,1275,2323 size=700x304
2026-12-02 08:18:45 UTC  CROP  P02 P02_c02.jpg scan_box=566,194,668,275 size=700x556
2026-12-02 08:20:27 UTC  READINGS  places=23 letters=45 seen_sha256=68913da6f5e417115961002e5c07eb4d5e8b269111f6ab8d51d63c3c829755f0
2026-12-02 08:27:21 UTC  APPLY  places=23 changed=10 page_sha256=7132d652e4a369e0f67c8e4a9d9fd00ac51daf48f3c0bb6564d4ed33abc0cbce answers_sha256=8311488d90e91c812900f3228f15bf4863eb9ec90d0c06a956c0e40e99902cba unknown_commands=0
2026-12-02 08:27:21 UTC  DONE  all conditions hold
2026-12-02 08:33:56 UTC  DONE  all conditions hold
```
