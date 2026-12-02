# How the run worked: Q93_02_93_144

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_02_93_144

Page: cote 93, scan 144. Written by tools/done.py from out/progress.log, 2026-12-02 09:04:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 18 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 18 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:41:22 UTC  PLACES  places=23 pictures=5 his=0 placed_by_map=29
2026-12-02 08:42:17 UTC  CROP  P01 P01_c01.jpg scan_box=542,61,658,156 size=700x573
2026-12-02 08:42:17 UTC  CROP  P02 P02_c01.jpg scan_box=1179,147,1551,225 size=700x147
2026-12-02 08:42:18 UTC  CROP  P03 P03_c01.jpg scan_box=839,263,924,346 size=700x684
2026-12-02 08:42:18 UTC  CROP  P03 P03_c02.jpg scan_box=543,343,790,488 size=700x411
2026-12-02 08:42:18 UTC  CROP  P04 P04_c01.jpg scan_box=895,558,1243,641 size=700x167
2026-12-02 08:42:18 UTC  CROP  P04 P04_c02.jpg scan_box=1257,533,1536,619 size=700x216
2026-12-02 08:42:18 UTC  CROP  P05 P05_c01.jpg scan_box=1503,650,1619,748 size=700x591
2026-12-02 08:42:18 UTC  CROP  P06 P06_c01.jpg scan_box=486,789,660,864 size=700x302
2026-12-02 08:42:19 UTC  CROP  P07 P07_c01.jpg scan_box=812,789,956,859 size=700x340
2026-12-02 08:42:19 UTC  CROP  P08 P08_c01.jpg scan_box=982,878,1214,968 size=700x272
2026-12-02 08:42:19 UTC  CROP  P09 P09_c01.jpg scan_box=618,1065,725,1159 size=700x615
2026-12-02 08:42:19 UTC  CROP  P10 P10_c01.jpg scan_box=1024,1193,1169,1263 size=700x338
2026-12-02 08:42:19 UTC  CROP  P11 P11_c01.jpg scan_box=1189,1182,1462,1255 size=700x187
2026-12-02 08:42:19 UTC  CROP  P12 P12_c01.jpg scan_box=679,1245,854,1304 size=700x236
2026-12-02 08:42:20 UTC  CROP  P14 P14_c01.jpg scan_box=618,1290,862,1356 size=700x189
2026-12-02 08:42:20 UTC  CROP  P16 P16_c01.jpg scan_box=722,1360,958,1448 size=700x261
2026-12-02 08:42:20 UTC  CROP  P17 P17_c01.jpg scan_box=282,1550,501,1613 size=700x201
2026-12-02 08:42:20 UTC  CROP  P18 P18_c01.jpg scan_box=283,1658,618,1744 size=700x180
2026-12-02 08:42:21 UTC  CROP  P19 P19_c01.jpg scan_box=776,1584,1150,1665 size=700x152
2026-12-02 08:42:21 UTC  CROP  P20 P20_c01.jpg scan_box=1064,1613,1237,1752 size=700x562
2026-12-02 08:42:21 UTC  CROP  P21 P21_c01.jpg scan_box=1269,1624,1666,1712 size=700x155
2026-12-02 08:42:21 UTC  CROP  P22 P22_c01.jpg scan_box=516,1736,633,1789 size=700x317
2026-12-02 08:42:22 UTC  CROP  P23 P23_c01.jpg scan_box=701,1801,824,1851 size=700x285
2026-12-02 08:42:22 UTC  CROP  P25 P25_c01.jpg scan_box=392,1883,585,1959 size=700x276
2026-12-02 08:42:22 UTC  CROP  P29 P29_c01.jpg scan_box=1457,1938,1560,2009 size=700x483
2026-12-02 08:44:59 UTC  READINGS  places=23 letters=45 seen_sha256=e5eaa2fdc47c3abce929877f019202ac9f86f81f25f7f65dd049537af9145dcf
2026-12-02 08:45:55 UTC  CROP  P04 P04_c03.jpg scan_box=1493,525,1633,630 size=700x525
2026-12-02 08:47:24 UTC  APPLY  places=23 changed=5 page_sha256=363c73a3b6c6ae18c7534e96a8a70d475b81bbe92505dbdeee2e2205056e15ba answers_sha256=5cb26ad2eafb9e1fe1080bab8db9b5a8a521c3dfd0f6ff304db10541fc0dbf18 unknown_commands=0
2026-12-02 08:47:24 UTC  DONE  all conditions hold
2026-12-02 09:04:56 UTC  DONE  all conditions hold
```
