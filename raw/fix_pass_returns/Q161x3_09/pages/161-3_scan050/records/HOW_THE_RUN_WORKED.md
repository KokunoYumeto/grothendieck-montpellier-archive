# How the run worked: Q161x3_09_161-3_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_09_161-3_050

Page: cote 161-3, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 09:40:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:56:07 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=10
2026-12-02 08:58:27 UTC  CROP  P01 P01_c01.jpg scan_box=162,48,287,305 size=340x700 on=G01
2026-12-02 08:58:27 UTC  CROP  P02 P02_c01.jpg scan_box=1308,1991,1476,2118 size=700x529 on=G04
2026-12-02 08:58:27 UTC  CROP  P03 P03_c01.jpg scan_box=715,1914,902,2071 size=700x588 on=G04
2026-12-02 08:58:27 UTC  CROP  P03 P03_c02.jpg scan_box=499,2018,621,2089 size=700x407 on=G04
2026-12-02 08:58:27 UTC  CROP  P04 P04_c01.jpg scan_box=1401,1522,1669,1716 size=700x507 on=G03
2026-12-02 08:58:27 UTC  CROP  P05 P05_c01.jpg scan_box=88,1625,410,1713 size=700x191 on=G04
2026-12-02 08:58:27 UTC  CROP  P05 P05_c02.jpg scan_box=625,1702,1123,1778 size=700x107 on=G04
2026-12-02 08:58:28 UTC  CROP  P06 P06_c01.jpg scan_box=1110,1260,1663,1389 size=700x163 on=G03
2026-12-02 08:58:28 UTC  CROP  P07 P07_c01.jpg scan_box=1420,725,1647,1094 size=431x700 on=G02
2026-12-02 08:58:28 UTC  CROP  P08 P08_c01.jpg scan_box=492,1298,1128,1376 size=700x86 on=G03
2026-12-02 08:58:28 UTC  CROP  P09 P09_c01.jpg scan_box=700,1069,1099,1171 size=700x179 on=G02
2026-12-02 08:58:28 UTC  CROP  P10 P10_c01.jpg scan_box=265,970,517,1082 size=700x311 on=G02
2026-12-02 08:58:29 UTC  CROP  P10 P10_c02.jpg scan_box=82,764,527,953 size=700x297 on=G01
2026-12-02 08:58:29 UTC  CROP  P10 P10_c03.jpg scan_box=298,556,814,795 size=700x324 on=G01
2026-12-02 08:59:54 UTC  READINGS  places=10 letters=20 seen_sha256=80e94069da0dc853924c3ad3fedc1300af0bd2460866f5a88617515574d76e2a
2026-12-02 09:01:07 UTC  CROP  P05 P05_c03.jpg scan_box=735,1718,834,1761 size=700x304 on=G04
2026-12-02 09:01:07 UTC  CROP  P09 P09_c02.jpg scan_box=20,1189,308,1295 size=700x258 on=G02
2026-12-02 09:04:03 UTC  APPLY  places=10 changed=3 page_sha256=ef66a1b2888fb97f1c342ba896ddc3962464bd1c9f23327462ee115691c1302c answers_sha256=742534cd4f0679109fe0adac1165ed2393e2cdfd3af42d88fbb27bbb1d941b4d unknown_commands=0
2026-12-02 09:04:04 UTC  DONE  all conditions hold
2026-12-02 09:40:03 UTC  DONE  all conditions hold
```
