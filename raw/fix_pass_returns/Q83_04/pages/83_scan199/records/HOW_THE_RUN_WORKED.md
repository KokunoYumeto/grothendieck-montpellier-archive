# How the run worked: Q83_04_83_199

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_04_83_199

Page: cote 83, scan 199. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:56:39 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=15
2026-12-02 12:58:38 UTC  CROP  P03 P03_c01.jpg scan_box=437,360,608,471 size=700x454
2026-12-02 12:58:39 UTC  CROP  P04 P04_c01.jpg scan_box=276,598,592,704 size=700x235
2026-12-02 12:58:39 UTC  CROP  P04 P04_c02.jpg scan_box=626,641,819,704 size=700x228
2026-12-02 12:58:39 UTC  CROP  P05 P05_c01.jpg scan_box=1516,429,1602,495 size=700x537 on=G01
2026-12-02 12:58:39 UTC  CROP  P06 P06_c01.jpg scan_box=1694,378,1794,457 size=700x553 on=G01
2026-12-02 12:58:40 UTC  CROP  P07 P07_c01.jpg scan_box=1759,395,1825,464 size=670x700 on=G01
2026-12-02 12:58:40 UTC  CROP  P08 P08_c01.jpg scan_box=1804,361,1888,433 size=700x600 on=G01
2026-12-02 12:58:40 UTC  CROP  P09 P09_c01.jpg scan_box=1907,316,2022,385 size=700x420 on=G01
2026-12-02 12:58:41 UTC  CROP  P11 P11_c01.jpg scan_box=261,794,685,906 size=700x185
2026-12-02 12:58:41 UTC  CROP  P12 P12_c01.jpg scan_box=583,882,886,977 size=700x219
2026-12-02 12:58:41 UTC  CROP  P12 P12_c02.jpg scan_box=1028,887,1538,1042 size=700x213
2026-12-02 12:58:41 UTC  CROP  P14 P14_c01.jpg scan_box=1687,796,1910,1078 size=554x700
2026-12-02 12:58:42 UTC  CROP  P14 P14_c02.jpg scan_box=1920,887,2344,1136 size=700x411
2026-12-02 12:58:42 UTC  CROP  P15 P15_c01.jpg scan_box=110,1026,388,1123 size=700x244
2026-12-02 12:58:42 UTC  CROP  P16 P16_c01.jpg scan_box=1893,1256,2156,1353 size=700x258
2026-12-02 12:58:42 UTC  CROP  P17 P17_c01.jpg scan_box=968,1352,1198,1456 size=700x317
2026-12-02 12:58:43 UTC  CROP  P18 P18_c01.jpg scan_box=1356,1336,1598,1599 size=644x700
2026-12-02 12:58:43 UTC  CROP  P19 P19_c01.jpg scan_box=488,1412,875,1555 size=700x259
2026-12-02 12:58:43 UTC  CROP  P21 P21_c01.jpg scan_box=798,1585,1330,1668 size=700x109
2026-12-02 12:58:43 UTC  CROP  P22 P22_c01.jpg scan_box=1852,1571,2180,1660 size=700x190
2026-12-02 12:58:43 UTC  CROP  P24 P24_c01.jpg scan_box=0,1543,180,1675 size=700x513 on=page.jpg
2026-12-02 13:00:34 UTC  READINGS  places=18 letters=35 seen_sha256=e0e417cd281ea0fb38c3af8b4fdaa1900cc2d731feea051b6d972bc9f6281ebc
2026-12-02 13:01:43 UTC  CROP  P12 P12_c03.jpg scan_box=1201,954,1543,1056 size=700x209
2026-12-02 13:01:43 UTC  CROP  P12 P12_c04.jpg scan_box=842,882,1117,966 size=700x214
2026-12-02 13:01:43 UTC  CROP  P21 P21_c02.jpg scan_box=1000,1590,1163,1663 size=700x313
2026-12-02 13:01:44 UTC  CROP  P22 P22_c02.jpg scan_box=1991,1539,2347,1671 size=700x260 on=page.jpg
2026-12-02 13:04:25 UTC  APPLY  places=18 changed=10 page_sha256=c416f249378220d48e43eec121a99d47af48f2cd296895eae2a79bddaf8d7119 answers_sha256=9c6c4fd283d74cd02479edec09eada4f1a6c39b3f9739162c959ac77dd93e783 unknown_commands=0
2026-12-02 13:04:25 UTC  DONE  all conditions hold
2026-12-02 13:25:38 UTC  APPLY  places=18 changed=10 page_sha256=c416f249378220d48e43eec121a99d47af48f2cd296895eae2a79bddaf8d7119 answers_sha256=5471fe468b2a5795b44accaf1d085eb7eab24a50838ca5f87738c7ccacedb07f unknown_commands=0
2026-12-02 13:25:38 UTC  DONE  all conditions hold
2026-12-02 13:26:16 UTC  DONE  all conditions hold
```
