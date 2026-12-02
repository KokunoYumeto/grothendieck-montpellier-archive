# How the run worked: Q134x2_21_134-2_088

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_21_134-2_088

Page: cote 134-2, scan 88. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 32 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 23 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 20 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:44 UTC  PLACES  places=29 pictures=10 his=5 placed_by_map=29
2026-12-02 08:39:06 UTC  CROP  P01 P01_c01.jpg scan_box=1085,166,1206,217 size=700x295
2026-12-02 08:39:06 UTC  CROP  P02 P02_c01.jpg scan_box=1188,257,1280,317 size=700x457
2026-12-02 08:39:06 UTC  CROP  P03 P03_c01.jpg scan_box=1444,271,1577,320 size=700x258
2026-12-02 08:39:06 UTC  CROP  P04 P04_c01.jpg scan_box=205,312,498,371 size=700x141
2026-12-02 08:39:07 UTC  CROP  P05 P05_c01.jpg scan_box=979,323,1061,371 size=700x410
2026-12-02 08:39:07 UTC  CROP  P06 P06_c01.jpg scan_box=1049,331,1338,375 size=700x107
2026-12-02 08:39:07 UTC  CROP  P06 P06_c02.jpg scan_box=1318,329,1635,378 size=700x108
2026-12-02 08:39:07 UTC  CROP  P07 P07_c01.jpg scan_box=593,430,795,484 size=700x187
2026-12-02 08:39:07 UTC  CROP  P08 P08_c01.jpg scan_box=1204,414,1285,476 size=700x536
2026-12-02 08:39:08 UTC  CROP  P09 P09_c01.jpg scan_box=1327,433,1433,477 size=700x291
2026-12-02 08:39:08 UTC  CROP  P10 P10_c01.jpg scan_box=574,471,654,530 size=700x516
2026-12-02 08:39:08 UTC  CROP  P11 P11_c01.jpg scan_box=1358,592,1552,642 size=700x180
2026-12-02 08:39:08 UTC  CROP  P12 P12_c01.jpg scan_box=1355,699,1419,747 size=700x525
2026-12-02 08:39:08 UTC  CROP  P13 P13_c01.jpg scan_box=323,747,389,795 size=700x509
2026-12-02 08:39:08 UTC  CROP  P14 P14_c01.jpg scan_box=982,958,1083,1008 size=700x347
2026-12-02 08:39:09 UTC  CROP  P15 P15_c01.jpg scan_box=1456,1008,1551,1064 size=700x413
2026-12-02 08:39:09 UTC  CROP  P16 P16_c01.jpg scan_box=1611,1014,1664,1059 size=700x594
2026-12-02 08:39:09 UTC  CROP  P17 P17_c01.jpg scan_box=300,1058,397,1114 size=700x404
2026-12-02 08:40:14 UTC  CROP  P18 P18_c01.jpg scan_box=213,1307,350,1365 size=700x296
2026-12-02 08:40:14 UTC  CROP  P19 P19_c01.jpg scan_box=202,1432,298,1503 size=700x518
2026-12-02 08:40:14 UTC  CROP  P20 P20_c01.jpg scan_box=1005,1439,1067,1494 size=700x621
2026-12-02 08:40:14 UTC  CROP  P21 P21_c01.jpg scan_box=554,1502,637,1554 size=700x439
2026-12-02 08:40:14 UTC  CROP  P22 P22_c01.jpg scan_box=1180,1506,1302,1552 size=700x264
2026-12-02 08:40:15 UTC  CROP  P23 P23_c01.jpg scan_box=1098,1611,1632,1659 size=700x63
2026-12-02 08:40:15 UTC  CROP  P23 P23_c02.jpg scan_box=203,1662,610,1715 size=700x91
2026-12-02 08:40:15 UTC  CROP  P23 P23_c03.jpg scan_box=594,1663,995,1715 size=700x91
2026-12-02 08:40:15 UTC  CROP  P24 P24_c01.jpg scan_box=339,1704,447,1760 size=700x363
2026-12-02 08:40:15 UTC  CROP  P25 P25_c01.jpg scan_box=279,1768,353,1816 size=700x454
2026-12-02 08:40:16 UTC  CROP  P26 P26_c01.jpg scan_box=1370,1757,1480,1838 size=700x515
2026-12-02 08:40:16 UTC  CROP  P27 P27_c01.jpg scan_box=300,1924,559,1997 size=700x197
2026-12-02 08:40:16 UTC  CROP  P28 P28_c01.jpg scan_box=1431,1909,1620,1969 size=700x222
2026-12-02 08:40:16 UTC  CROP  P29 P29_c01.jpg scan_box=358,2105,431,2155 size=700x479
2026-12-02 08:41:24 UTC  READINGS  places=29 letters=58 seen_sha256=aa535ac71150bd06f94a43cd379bb3d5666df820f56d1d7041b5ae9d5fe181c9
2026-12-02 08:45:50 UTC  APPLY  places=29 changed=9 page_sha256=d83327d90031102f32afe52dbeb06ef41d4a596702b3a672aca4c83a107bcc4b answers_sha256=9d9b508a032ce666f7051d13786b5375c06fbca32ac688f0790dd4fcba4516aa unknown_commands=0
2026-12-02 08:45:51 UTC  DONE  all conditions hold
2026-12-02 08:48:51 UTC  APPLY  places=29 changed=9 page_sha256=d83327d90031102f32afe52dbeb06ef41d4a596702b3a672aca4c83a107bcc4b answers_sha256=2e11a7ebb7fd1f27dcfbbb590c363d0de188b9dde284d717c7b9210fbd355d78 unknown_commands=0
2026-12-02 08:48:52 UTC  DONE  all conditions hold
2026-12-02 08:49:43 UTC  DONE  all conditions hold
```
