# How the run worked: Q161x2_07_161-2_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_07_161-2_064

Page: cote 161-2, scan 64. Written by tools/done.py from out/progress.log, 2026-12-02 12:32:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 7 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:08:21 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=32
2026-12-02 12:09:38 UTC  CROP  P01 P01_c01.jpg scan_box=735,188,874,238 size=700x252
2026-12-02 12:09:38 UTC  CROP  P05 P05_c01.jpg scan_box=1302,287,1712,389 size=700x174
2026-12-02 12:09:38 UTC  CROP  P06 P06_c01.jpg scan_box=406,451,604,510 size=700x209
2026-12-02 12:09:38 UTC  CROP  P08 P08_c01.jpg scan_box=473,498,647,570 size=700x290
2026-12-02 12:09:38 UTC  CROP  P10 P10_c01.jpg scan_box=285,573,941,645 size=700x77
2026-12-02 12:09:38 UTC  CROP  P13 P13_c01.jpg scan_box=671,647,832,708 size=700x265
2026-12-02 12:09:39 UTC  CROP  P13 P13_c02.jpg scan_box=697,876,1042,975 size=700x201
2026-12-02 12:09:39 UTC  CROP  P14 P14_c01.jpg scan_box=536,1137,746,1195 size=700x193
2026-12-02 12:09:39 UTC  CROP  P15 P15_c01.jpg scan_box=796,1208,1125,1270 size=700x132
2026-12-02 12:09:39 UTC  CROP  P16 P16_c01.jpg scan_box=1505,1350,1614,1393 size=700x276
2026-12-02 12:09:39 UTC  CROP  P18 P18_c01.jpg scan_box=294,1456,530,1522 size=700x196
2026-12-02 12:09:39 UTC  CROP  P19 P19_c01.jpg scan_box=666,1468,789,1520 size=700x296
2026-12-02 12:09:40 UTC  CROP  P20 P20_c01.jpg scan_box=885,1465,988,1519 size=700x367
2026-12-02 12:09:40 UTC  CROP  P21 P21_c01.jpg scan_box=1008,1463,1239,1524 size=700x185
2026-12-02 12:09:40 UTC  CROP  P22 P22_c01.jpg scan_box=1230,1461,1310,1507 size=700x402
2026-12-02 12:09:40 UTC  CROP  P23 P23_c01.jpg scan_box=1311,1458,1630,1526 size=700x149
2026-12-02 12:09:40 UTC  CROP  P24 P24_c01.jpg scan_box=514,1537,673,1609 size=700x317
2026-12-02 12:09:40 UTC  CROP  P26 P26_c01.jpg scan_box=1025,1608,1161,1676 size=700x350
2026-12-02 12:09:40 UTC  CROP  P27 P27_c01.jpg scan_box=1506,1610,1566,1668 size=700x677
2026-12-02 12:09:41 UTC  CROP  P30 P30_c01.jpg scan_box=211,1791,745,1840 size=700x64
2026-12-02 12:09:41 UTC  CROP  P30 P30_c02.jpg scan_box=683,1789,1173,1839 size=700x71
2026-12-02 12:09:41 UTC  CROP  P31 P31_c01.jpg scan_box=393,1892,516,1945 size=700x302
2026-12-02 12:09:41 UTC  CROP  P32 P32_c01.jpg scan_box=741,1887,904,1945 size=700x249
2026-12-02 12:09:41 UTC  CROP  P33 P33_c01.jpg scan_box=98,1097,260,1613 size=220x700 on=page.jpg
2026-12-02 12:10:59 UTC  READINGS  places=22 letters=44 seen_sha256=91596c581be7767c620696de3f1d0ed5c8205891ef833da6b0ee2c6dbe39d508
2026-12-02 12:12:29 UTC  CROP  P13 P13_c03.jpg scan_box=1015,719,1176,774 size=700x239
2026-12-02 12:12:29 UTC  CROP  P31 P31_c02.jpg scan_box=526,1892,727,1941 size=700x171
2026-12-02 12:12:29 UTC  CROP  X01 X01_c01.jpg scan_box=265,1411,585,1484 size=700x160 on=G05
2026-12-02 12:14:58 UTC  APPLY  places=22 changed=10 page_sha256=607f28dec77b31534a1c3521027636b15bceedab664063b0e30e15f01c75994d answers_sha256=f03f39b11b0c9e8f13ac6bfc8595fe226a53f495c9fac4e5d4d85300648512d7 unknown_commands=0
2026-12-02 12:14:58 UTC  DONE  all conditions hold
2026-12-02 12:29:42 UTC  APPLY  places=22 changed=10 page_sha256=4453fa020594b55df64cb4f49279425395d1eee2f508d3885e68504a45da71d3 answers_sha256=dfbc0b5112194dc3540d217aa62c6e4102fff5cbd580a63f28215abbca45816c unknown_commands=0
2026-12-02 12:29:43 UTC  DONE  all conditions hold
2026-12-02 12:31:09 UTC  APPLY  places=22 changed=10 page_sha256=4453fa020594b55df64cb4f49279425395d1eee2f508d3885e68504a45da71d3 answers_sha256=42706a11a4886491d67fae329a6445ccd555c7ca23b119131137ffd57b67a92c unknown_commands=0
2026-12-02 12:31:09 UTC  DONE  all conditions hold
2026-12-02 12:32:08 UTC  DONE  all conditions hold
```
