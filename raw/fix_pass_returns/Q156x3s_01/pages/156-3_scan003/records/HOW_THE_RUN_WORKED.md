# How the run worked: Q156x3s_01_156-3_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_01_156-3_003

Page: cote 156-3, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 15:50:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:42:56 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-02 15:44:53 UTC  CROP  P01 P01_c01.jpg scan_box=496,267,691,389 size=700x438
2026-12-02 15:44:53 UTC  CROP  P02 P02_c01.jpg scan_box=483,657,580,753 size=700x693
2026-12-02 15:44:53 UTC  CROP  P03 P03_c01.jpg scan_box=770,619,1299,753 size=700x177
2026-12-02 15:44:53 UTC  CROP  P04 P04_c01.jpg scan_box=614,752,948,924 size=700x360
2026-12-02 15:44:54 UTC  CROP  P04 P04_c02.jpg scan_box=1318,734,1677,880 size=700x285
2026-12-02 15:44:54 UTC  CROP  P05 P05_c01.jpg scan_box=581,883,856,1090 size=700x527 on=page.jpg
2026-12-02 15:44:54 UTC  CROP  P06 P06_c01.jpg scan_box=1262,1744,1400,1826 size=700x416
2026-12-02 15:44:54 UTC  CROP  P07 P07_c01.jpg scan_box=669,1834,861,1940 size=700x386
2026-12-02 15:44:54 UTC  CROP  P08 P08_c01.jpg scan_box=578,1996,829,2241 size=700x683
2026-12-02 15:44:54 UTC  CROP  P10 P10_c01.jpg scan_box=1035,2148,1268,2257 size=700x327
2026-12-02 15:44:55 UTC  CROP  P12 P12_c01.jpg scan_box=19,740,625,1417 size=627x700 on=page.jpg
2026-12-02 15:44:55 UTC  CROP  P13 P13_c01.jpg scan_box=11,2029,355,2340 size=700x633 on=page.jpg
2026-12-02 15:45:43 UTC  CROP  P05 P05_c02.jpg scan_box=239,891,617,1043 size=700x281 on=page.jpg
2026-12-02 15:45:43 UTC  CROP  P13 P13_c02.jpg scan_box=6,1481,358,1966 size=508x700 on=M02
2026-12-02 15:47:35 UTC  READINGS  places=11 letters=12 seen_sha256=b45f00e8c4e8cd0b09fd220790d73a447ee0c3c1752e3ad1ad5cd02e50304598
2026-12-02 15:48:28 UTC  CROP  X01 X01_c01.jpg scan_box=276,1882,412,1959 size=700x396 on=G02
2026-12-02 15:50:56 UTC  APPLY  places=11 changed=6 page_sha256=e73ef29211b3989147723f6a6754c26c93d22f221ab752b8b3469b637352b278 answers_sha256=4025a587d590e77952c9e8beb629c510fc361521d28f698c9679ba2661063896 unknown_commands=0
2026-12-02 15:50:56 UTC  DONE  all conditions hold
```
