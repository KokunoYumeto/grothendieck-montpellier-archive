# How the run worked: Q138_04_138_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q138_04_138_025

Page: cote 138, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 13:15:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:58:24 UTC  PLACES  places=7 pictures=6 his=0 placed_by_map=23
2026-12-02 12:59:57 UTC  CROP  P07 P07_c01.jpg scan_box=429,474,848,624 size=700x251
2026-12-02 12:59:57 UTC  CROP  P12 P12_c01.jpg scan_box=769,1016,872,1122 size=680x700
2026-12-02 12:59:57 UTC  CROP  P16 P16_c01.jpg scan_box=671,1948,886,2066 size=700x384
2026-12-02 12:59:57 UTC  CROP  P16 P16_c02.jpg scan_box=981,1949,1600,2064 size=700x130
2026-12-02 12:59:58 UTC  CROP  P19 P19_c01.jpg scan_box=237,2282,710,2350 size=700x101
2026-12-02 12:59:58 UTC  CROP  P22 P22_c01.jpg scan_box=1306,2291,1509,2350 size=700x203
2026-12-02 12:59:58 UTC  CROP  P25 P25_c01.jpg scan_box=27,1295,227,1670 size=373x700 on=page.jpg
2026-12-02 12:59:58 UTC  CROP  P25 P25_c02.jpg scan_box=27,948,227,1335 size=362x700 on=page.jpg
2026-12-02 12:59:58 UTC  CROP  P26 P26_c01.jpg scan_box=15,1949,235,2268 size=483x700 on=page.jpg
2026-12-02 12:59:59 UTC  CROP  P26 P26_c02.jpg scan_box=15,1678,235,1993 size=489x700 on=page.jpg
2026-12-02 13:01:36 UTC  READINGS  places=7 letters=14 seen_sha256=df7adac36b1fe7ec5a0146948875ad4e1e2a1bd80aa01c4a1a7a8678dff3f92c
2026-12-02 13:03:26 UTC  CROP  P25 P25_c03.jpg scan_box=123,968,247,1296 size=265x700 on=page.jpg
2026-12-02 13:06:28 UTC  APPLY  places=7 changed=4 page_sha256=740b7b5ace43bc606f6d8fe798876ff27a6de6bd7cac2f1a18d2131f8bc74899 answers_sha256=4fd9ec16d2c82dfb4777819bd1532de715f7fb62a861cdc4f0f121ea7c731a66 unknown_commands=1
2026-12-02 13:06:28 UTC  DONE  all conditions hold
2026-12-02 13:10:01 UTC  DONE  all conditions hold
2026-12-02 13:15:30 UTC  DONE  all conditions hold
```
