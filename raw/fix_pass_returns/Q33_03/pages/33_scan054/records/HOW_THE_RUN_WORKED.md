# How the run worked: Q33_03_33_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_03_33_054

Page: cote 33, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:24:33 UTC  PLACES  places=11 pictures=3 his=0 placed_by_map=12
2026-12-02 11:26:12 UTC  CROP  P02 P02_c01.jpg scan_box=889,166,1218,262 size=700x204
2026-12-02 11:26:12 UTC  CROP  P04 P04_c01.jpg scan_box=1203,113,1718,181 size=700x92 on=page.jpg
2026-12-02 11:26:12 UTC  CROP  P05 P05_c01.jpg scan_box=466,391,642,463 size=700x286
2026-12-02 11:26:13 UTC  CROP  P06 P06_c01.jpg scan_box=1211,509,1419,610 size=700x340
2026-12-02 11:26:13 UTC  CROP  P06 P06_c02.jpg scan_box=603,504,697,591 size=700x648
2026-12-02 11:26:13 UTC  CROP  P07 P07_c01.jpg scan_box=584,848,839,919 size=700x195
2026-12-02 11:26:13 UTC  CROP  P07 P07_c02.jpg scan_box=483,911,920,973 size=700x99
2026-12-02 11:26:13 UTC  CROP  P07 P07_c03.jpg scan_box=1195,846,1500,940 size=700x216
2026-12-02 11:26:13 UTC  CROP  P08 P08_c01.jpg scan_box=580,1116,834,1196 size=700x220
2026-12-02 11:26:14 UTC  CROP  P09 P09_c01.jpg scan_box=1203,1128,1305,1175 size=700x323
2026-12-02 11:26:14 UTC  CROP  P10 P10_c01.jpg scan_box=242,1224,457,1313 size=700x290
2026-12-02 11:26:14 UTC  CROP  P11 P11_c01.jpg scan_box=591,1285,908,1410 size=700x276
2026-12-02 11:26:14 UTC  CROP  P12 P12_c01.jpg scan_box=487,1438,602,1514 size=700x463
2026-12-02 11:26:14 UTC  CROP  P13 P13_c01.jpg scan_box=31,2133,134,2212 size=700x537 on=page.jpg
2026-12-02 11:28:24 UTC  READINGS  places=11 letters=19 seen_sha256=a1bc7367439945c9e3bab793403974f4eeffb7ca13b8aaa5f87ba620657b25e1
2026-12-02 11:31:58 UTC  APPLY  places=11 changed=7 page_sha256=bb4a0444f22332e8d0ed4567ee2c51e86460ba10fe4c0a0462132c65bccae889 answers_sha256=0570103ae76a792eb28e91ca6c626a2881aad0cfa0a621bd439faf8bcdccdfc5 unknown_commands=0
2026-12-02 11:31:58 UTC  DONE  all conditions hold
2026-12-02 12:09:02 UTC  DONE  all conditions hold
```
