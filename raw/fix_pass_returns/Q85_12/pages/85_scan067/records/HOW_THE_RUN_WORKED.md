# How the run worked: Q85_12_85_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_12_85_067

Page: cote 85, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:00:46 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=20
2026-12-02 12:01:43 UTC  CROP  P01 P01_c01.jpg scan_box=638,16,763,67 size=700x286
2026-12-02 12:01:44 UTC  CROP  P02 P02_c01.jpg scan_box=315,130,465,184 size=700x252
2026-12-02 12:01:44 UTC  CROP  P06 P06_c01.jpg scan_box=773,328,868,397 size=700x508
2026-12-02 12:01:44 UTC  CROP  P09 P09_c01.jpg scan_box=1031,417,1112,482 size=700x562
2026-12-02 12:01:44 UTC  CROP  P10 P10_c01.jpg scan_box=585,808,1035,899 size=700x142
2026-12-02 12:01:44 UTC  CROP  P10 P10_c02.jpg scan_box=574,919,936,1002 size=700x160
2026-12-02 12:01:45 UTC  CROP  P11 P11_c01.jpg scan_box=559,1187,704,1259 size=700x348
2026-12-02 12:01:45 UTC  CROP  P12 P12_c01.jpg scan_box=776,1180,920,1248 size=700x331
2026-12-02 12:01:45 UTC  CROP  P13 P13_c01.jpg scan_box=498,1289,916,1452 size=700x273
2026-12-02 12:01:45 UTC  CROP  P14 P14_c01.jpg scan_box=581,1450,680,1523 size=700x516
2026-12-02 12:01:45 UTC  CROP  P15 P15_c01.jpg scan_box=925,1596,1085,1660 size=700x280
2026-12-02 12:01:46 UTC  CROP  P16 P16_c01.jpg scan_box=1139,1610,1206,1659 size=700x512
2026-12-02 12:01:46 UTC  CROP  P19 P19_c01.jpg scan_box=1027,2129,1148,2192 size=700x364
2026-12-02 12:01:46 UTC  CROP  P20 P20_c01.jpg scan_box=1272,2123,1418,2188 size=700x312
2026-12-02 12:02:48 UTC  READINGS  places=12 letters=24 seen_sha256=6654a5599dbc8f86ca17f8f95bf3ffe117241e7c518400c48c74e9da37716382
2026-12-02 12:03:49 UTC  CROP  P01 P01_c02.jpg scan_box=315,59,664,124 size=700x130
2026-12-02 12:03:49 UTC  CROP  P10 P10_c03.jpg scan_box=1311,854,1675,971 size=700x225 on=page.jpg
2026-12-02 12:05:42 UTC  APPLY  places=12 changed=7 page_sha256=b7b540b49264cac455b627660a783a97f1918b3249fac36651467e77b5f1745d answers_sha256=c070e9364e530e17bd8dd5f828e7ae14c6b2672bba2f8efc38762747de057169 unknown_commands=0
2026-12-02 12:05:42 UTC  DONE  all conditions hold
2026-12-02 12:07:09 UTC  APPLY  places=12 changed=7 page_sha256=b7b540b49264cac455b627660a783a97f1918b3249fac36651467e77b5f1745d answers_sha256=edb1e53e2bf3aa85355d316e3932bbed79f82a748023f3649082b013f8608b5d unknown_commands=0
2026-12-02 12:07:09 UTC  DONE  all conditions hold
2026-12-02 12:08:21 UTC  DONE  all conditions hold
```
