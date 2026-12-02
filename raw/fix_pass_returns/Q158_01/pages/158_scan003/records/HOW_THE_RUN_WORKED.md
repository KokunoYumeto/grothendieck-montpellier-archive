# How the run worked: Q158_01_158_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q158_01_158_003

Page: cote 158, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 13:34:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:02:16 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=10
2026-12-02 13:03:29 UTC  CROP  P01 P01_c01.jpg scan_box=417,266,529,351 size=700x531
2026-12-02 13:03:30 UTC  CROP  P02 P02_c01.jpg scan_box=294,466,411,570 size=700x622
2026-12-02 13:03:31 UTC  CROP  P02 P02_c02.jpg scan_box=1143,331,1560,422 size=700x153
2026-12-02 13:03:32 UTC  CROP  P03 P03_c01.jpg scan_box=244,624,315,711 size=571x700
2026-12-02 13:03:33 UTC  CROP  P03 P03_c02.jpg scan_box=596,641,808,744 size=700x340
2026-12-02 13:03:34 UTC  CROP  P04 P04_c01.jpg scan_box=1125,577,1549,694 size=700x193
2026-12-02 13:03:35 UTC  CROP  P04 P04_c02.jpg scan_box=1208,925,1382,1014 size=700x358
2026-12-02 13:03:36 UTC  CROP  P05 P05_c01.jpg scan_box=193,1133,345,1312 size=594x700
2026-12-02 13:03:37 UTC  CROP  P05 P05_c02.jpg scan_box=222,1320,359,1474 size=623x700
2026-12-02 13:03:37 UTC  CROP  P05 P05_c03.jpg scan_box=1250,1281,1679,1380 size=700x162
2026-12-02 13:03:38 UTC  CROP  P06 P06_c01.jpg scan_box=293,1490,400,1633 size=524x700
2026-12-02 13:03:39 UTC  CROP  P06 P06_c02.jpg scan_box=740,1402,1245,1504 size=700x141
2026-12-02 13:03:40 UTC  CROP  P07 P07_c01.jpg scan_box=1073,1554,1257,1763 size=616x700
2026-12-02 13:03:41 UTC  CROP  P08 P08_c01.jpg scan_box=981,1773,1435,2017 size=700x376
2026-12-02 13:03:41 UTC  CROP  P09 P09_c01.jpg scan_box=450,1867,712,2072 size=700x548
2026-12-02 13:03:42 UTC  CROP  P10 P10_c01.jpg scan_box=412,2102,832,2326 size=700x373 on=page.jpg
2026-12-02 13:04:46 UTC  READINGS  places=10 letters=20 seen_sha256=ca208368839cd65997425d9197933dcddfac11f99ec72361cf6efc3eb167cbc5
2026-12-02 13:08:15 UTC  APPLY  places=10 changed=7 page_sha256=dfbfa6951004f46bdce766a18c870c1562156bc24d07bcb32cc8808630906bf8 answers_sha256=35b9f4c12fc895b52f2aa6b3954e599c7352097ff8deab99277efd74e446b9a4 unknown_commands=0
2026-12-02 13:08:15 UTC  DONE  all conditions hold
2026-12-02 13:34:40 UTC  DONE  all conditions hold
```
