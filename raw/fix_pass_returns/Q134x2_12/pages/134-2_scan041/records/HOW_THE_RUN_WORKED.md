# How the run worked: Q134x2_12_134-2_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_12_134-2_041

Page: cote 134-2, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 11 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:22:40 UTC  PLACES  places=17 pictures=9 his=0 placed_by_map=28
2026-12-02 08:23:17 UTC  CROP  P01 P01_c01.jpg scan_box=669,102,784,178 size=700x463
2026-12-02 08:23:17 UTC  CROP  P02 P02_c01.jpg scan_box=981,103,1097,181 size=700x471
2026-12-02 08:23:17 UTC  CROP  P05 P05_c01.jpg scan_box=1468,285,1658,339 size=700x199
2026-12-02 08:23:17 UTC  CROP  P06 P06_c01.jpg scan_box=1472,563,1635,617 size=700x232
2026-12-02 08:23:17 UTC  CROP  P07 P07_c01.jpg scan_box=782,604,888,669 size=700x429
2026-12-02 08:23:17 UTC  CROP  P08 P08_c01.jpg scan_box=943,661,1202,722 size=700x165
2026-12-02 08:23:18 UTC  CROP  P09 P09_c01.jpg scan_box=878,726,955,777 size=700x464
2026-12-02 08:23:18 UTC  CROP  P10 P10_c01.jpg scan_box=1272,722,1403,781 size=700x315
2026-12-02 08:23:18 UTC  CROP  P11 P11_c01.jpg scan_box=1523,729,1656,781 size=700x274
2026-12-02 08:23:18 UTC  CROP  P12 P12_c01.jpg scan_box=1524,834,1646,881 size=700x270
2026-12-02 08:23:18 UTC  CROP  P13 P13_c01.jpg scan_box=529,879,677,932 size=700x251
2026-12-02 08:23:18 UTC  CROP  P14 P14_c01.jpg scan_box=605,878,1108,929 size=700x71
2026-12-02 08:23:19 UTC  CROP  P15 P15_c01.jpg scan_box=1246,878,1528,936 size=700x144
2026-12-02 08:23:19 UTC  CROP  P18 P18_c01.jpg scan_box=1117,1086,1279,1162 size=700x328
2026-12-02 08:23:19 UTC  CROP  P22 P22_c01.jpg scan_box=124,1521,336,1596 size=700x248
2026-12-02 08:23:19 UTC  CROP  P24 P24_c01.jpg scan_box=302,1768,659,1848 size=700x157
2026-12-02 08:23:19 UTC  CROP  P24 P24_c02.jpg scan_box=654,1774,1094,1832 size=700x92
2026-12-02 08:23:20 UTC  CROP  P26 P26_c01.jpg scan_box=900,2013,993,2073 size=700x452
2026-12-02 08:23:53 UTC  READINGS  places=17 letters=33 seen_sha256=06b0d5d95b77d7b8d26d05f0f38b3cbfd76cbb39543fd6e37867f220bc9e10c5
2026-12-02 08:25:00 UTC  CROP  X01 X01_c01.jpg scan_box=1270,617,1343,673 size=700x537 on=G03
2026-12-02 08:25:01 UTC  CROP  X02 X02_c01.jpg scan_box=563,663,618,717 size=700x687 on=G03
2026-12-02 08:25:58 UTC  APPLY  places=17 changed=10 page_sha256=6f61f3d4289edc47350b76e69d5873a9ec86a63eca0bc233c748ee0b4bce6184 answers_sha256=d5e06bb0b942c95ed423ccae45845a189b0c715934437eb5d1b5415f5a91ee53 unknown_commands=0
2026-12-02 08:25:59 UTC  DONE  all conditions hold
2026-12-02 08:50:30 UTC  APPLY  places=17 changed=13 page_sha256=037d0935b4df82676075b316c028fac6c7bbab811232afe1bf161db47f35facd answers_sha256=80a8cacbbebae96c29a2cf33cde285059c57a6ca48ecab4d36aed80c400fabb1 unknown_commands=0
2026-12-02 08:50:30 UTC  DONE  all conditions hold
2026-12-02 08:53:17 UTC  DONE  all conditions hold
```
