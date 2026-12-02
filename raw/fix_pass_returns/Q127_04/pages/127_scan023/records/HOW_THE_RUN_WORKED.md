# How the run worked: Q127_04_127_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_04_127_023

Page: cote 127, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:09:02 UTC  PLACES  places=20 pictures=7 his=0 placed_by_map=28
2026-12-02 13:12:12 UTC  CROP  P01 P01_c01.jpg scan_box=974,94,1085,157 size=700x397
2026-12-02 13:12:13 UTC  CROP  P02 P02_c01.jpg scan_box=268,177,348,239 size=700x542
2026-12-02 13:12:13 UTC  CROP  P03 P03_c01.jpg scan_box=355,376,453,434 size=700x414
2026-12-02 13:12:13 UTC  CROP  P04 P04_c01.jpg scan_box=450,377,793,437 size=700x122
2026-12-02 13:12:13 UTC  CROP  P04 P04_c02.jpg scan_box=1220,346,1465,403 size=700x163
2026-12-02 13:12:13 UTC  CROP  P05 P05_c01.jpg scan_box=287,443,361,508 size=700x615
2026-12-02 13:12:13 UTC  CROP  P07 P07_c01.jpg scan_box=458,523,709,594 size=700x198
2026-12-02 13:12:14 UTC  CROP  P10 P10_c01.jpg scan_box=303,899,607,972 size=700x168
2026-12-02 13:12:14 UTC  CROP  P11 P11_c01.jpg scan_box=1411,881,1634,952 size=700x223
2026-12-02 13:12:14 UTC  CROP  P12 P12_c01.jpg scan_box=1554,1131,1739,1207 size=700x288
2026-12-02 13:12:14 UTC  CROP  P14 P14_c01.jpg scan_box=794,1359,1083,1444 size=700x206
2026-12-02 13:12:14 UTC  CROP  P17 P17_c01.jpg scan_box=622,1535,915,1616 size=700x194
2026-12-02 13:12:15 UTC  CROP  P19 P19_c01.jpg scan_box=949,1681,1048,1736 size=700x389 on=G06
2026-12-02 13:12:15 UTC  CROP  P21 P21_c01.jpg scan_box=1173,1736,1369,1799 size=700x225
2026-12-02 13:12:15 UTC  CROP  P22 P22_c01.jpg scan_box=1493,1737,1600,1801 size=700x419
2026-12-02 13:12:15 UTC  CROP  P23 P23_c01.jpg scan_box=1545,1810,1623,1894 size=650x700
2026-12-02 13:12:15 UTC  CROP  P24 P24_c01.jpg scan_box=265,1642,536,1769 size=700x328
2026-12-02 13:12:16 UTC  CROP  P24 P24_c02.jpg scan_box=261,1763,776,1843 size=700x109
2026-12-02 13:12:16 UTC  CROP  P25 P25_c01.jpg scan_box=712,1888,930,1972 size=700x270
2026-12-02 13:12:16 UTC  CROP  P26 P26_c01.jpg scan_box=939,2044,1195,2119 size=700x205
2026-12-02 13:12:16 UTC  CROP  P27 P27_c01.jpg scan_box=1057,2118,1445,2181 size=700x114
2026-12-02 13:12:17 UTC  CROP  P28 P28_c01.jpg scan_box=375,2168,961,2212 size=700x53
2026-12-02 13:13:53 UTC  CROP  P24 P24_c03.jpg scan_box=269,1774,366,1835 size=700x440
2026-12-02 13:14:43 UTC  READINGS  places=20 letters=38 seen_sha256=8fec168b24367b2e1a32eaf7cae3edb3b44a352edb85b1d16d448b5b1efc1f4a
2026-12-02 13:18:07 UTC  CROP  X01 X01_c01.jpg scan_box=549,1208,733,1275 size=700x255 on=G04
2026-12-02 13:18:07 UTC  CROP  X02 X02_c01.jpg scan_box=1287,2040,1491,2107 size=700x230 on=G07
2026-12-02 13:18:07 UTC  CROP  X03 X03_c01.jpg scan_box=1003,1964,1213,2040 size=700x253 on=G07
2026-12-02 13:22:20 UTC  APPLY  places=20 changed=10 page_sha256=7244df20b746bfd5b494c030cf051cf4ec88ac6a7d7863e80e2128454e8020ee answers_sha256=ad19385663010b49ad5289acbd0895ffc8d189b53b2b3f4d293c2f846145ba0e unknown_commands=0
2026-12-02 13:22:21 UTC  DONE  all conditions hold
2026-12-02 13:26:22 UTC  DONE  all conditions hold
```
