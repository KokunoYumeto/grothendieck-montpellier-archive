# How the run worked: Q160_04_160_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_04_160_020

Page: cote 160, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:41:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:38 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=10
2026-12-02 13:10:19 UTC  CROP  P01 P01_c01.jpg scan_box=39,25,605,114 size=700x110
2026-12-02 13:10:19 UTC  CROP  P02 P02_c01.jpg scan_box=94,28,247,184 size=687x700
2026-12-02 13:10:20 UTC  CROP  P02 P02_c02.jpg scan_box=604,38,745,162 size=700x616
2026-12-02 13:10:20 UTC  CROP  P02 P02_c03.jpg scan_box=1206,54,1434,178 size=700x381
2026-12-02 13:10:20 UTC  CROP  P03 P03_c01.jpg scan_box=28,551,363,1018 size=502x700
2026-12-02 13:10:21 UTC  CROP  P03 P03_c02.jpg scan_box=121,268,374,656 size=456x700
2026-12-02 13:10:21 UTC  CROP  P03 P03_c03.jpg scan_box=361,177,820,590 size=700x630
2026-12-02 13:10:22 UTC  CROP  P03 P03_c04.jpg scan_box=374,617,804,714 size=700x158
2026-12-02 13:10:22 UTC  CROP  P04 P04_c01.jpg scan_box=381,697,573,931 size=574x700
2026-12-02 13:10:23 UTC  CROP  P04 P04_c02.jpg scan_box=647,614,868,1035 size=367x700
2026-12-02 13:10:23 UTC  CROP  P04 P04_c03.jpg scan_box=1151,771,1563,1024 size=700x430
2026-12-02 13:10:24 UTC  CROP  P05 P05_c01.jpg scan_box=396,1065,808,1182 size=700x199
2026-12-02 13:10:24 UTC  CROP  P05 P05_c02.jpg scan_box=796,1061,1422,1179 size=700x132
2026-12-02 13:10:25 UTC  CROP  P06 P06_c01.jpg scan_box=268,1285,606,1436 size=700x313
2026-12-02 13:10:25 UTC  CROP  P06 P06_c02.jpg scan_box=733,1276,1140,1435 size=700x273
2026-12-02 13:10:25 UTC  CROP  P07 P07_c01.jpg scan_box=998,1457,1214,1663 size=700x668
2026-12-02 13:10:26 UTC  CROP  P07 P07_c02.jpg scan_box=1101,1618,1627,1728 size=700x146
2026-12-02 13:10:26 UTC  CROP  P08 P08_c01.jpg scan_box=971,1653,1318,1831 size=700x359
2026-12-02 13:10:27 UTC  CROP  P08 P08_c02.jpg scan_box=1288,1658,1630,1842 size=700x377
2026-12-02 13:10:27 UTC  CROP  P09 P09_c01.jpg scan_box=578,1857,819,1971 size=700x331
2026-12-02 13:10:28 UTC  CROP  P09 P09_c02.jpg scan_box=1009,1972,1378,2103 size=700x249
2026-12-02 13:10:28 UTC  CROP  P10 P10_c01.jpg scan_box=475,2091,899,2204 size=700x187
2026-12-02 13:22:44 UTC  CROP  P04 P04_c04.jpg scan_box=1356,746,1676,894 size=700x324 on=page.jpg
2026-12-02 13:23:24 UTC  READINGS  places=12 letters=23 seen_sha256=be02bcc88ba12dc7899fa899a3e2a525fc78d4963ffab2b880057d0b5431e0d2
2026-12-02 13:25:10 UTC  CROP  P11 P11_c01.jpg scan_box=235,767,549,895 size=700x285 on=G03
2026-12-02 13:27:09 UTC  APPLY  places=12 changed=6 page_sha256=46c74f741cf82c1cc85790df95fdc36b55bc2e6cfe24eee4683b4a878f436426 answers_sha256=412b8d3abc7b99f66ab6df9d9f6e4b251579d6f832dd387c2bf96dcc77d73907 unknown_commands=0
2026-12-02 13:27:09 UTC  DONE  all conditions hold
2026-12-02 13:39:55 UTC  READINGS  places=12 letters=23 seen_sha256=62444e851a0ea15038999a4446b83dad004c4a7828fb8ed62ba2edccac5e9ed4
2026-12-02 13:39:56 UTC  APPLY  places=12 changed=6 page_sha256=46c74f741cf82c1cc85790df95fdc36b55bc2e6cfe24eee4683b4a878f436426 answers_sha256=412b8d3abc7b99f66ab6df9d9f6e4b251579d6f832dd387c2bf96dcc77d73907 unknown_commands=0
2026-12-02 13:39:56 UTC  DONE  all conditions hold
2026-12-02 13:41:33 UTC  DONE  all conditions hold
```
