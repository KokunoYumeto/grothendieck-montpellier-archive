# How the run worked: Q156x4sm_13_156-4_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4sm_13_156-4_081

Page: cote 156-4, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 15:43:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:36:20 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=23
2026-12-02 15:37:29 UTC  CROP  P05 P05_c01.jpg scan_box=325,371,592,485 size=700x299
2026-12-02 15:37:29 UTC  CROP  P07 P07_c01.jpg scan_box=731,663,1068,742 size=700x164
2026-12-02 15:37:29 UTC  CROP  P08 P08_c01.jpg scan_box=317,798,478,907 size=700x474
2026-12-02 15:37:29 UTC  CROP  P09 P09_c01.jpg scan_box=941,854,1634,946 size=700x93
2026-12-02 15:37:29 UTC  CROP  P11 P11_c01.jpg scan_box=275,1411,781,1535 size=700x172
2026-12-02 15:37:30 UTC  CROP  P12 P12_c01.jpg scan_box=997,1393,1184,1473 size=700x299
2026-12-02 15:37:30 UTC  CROP  P13 P13_c01.jpg scan_box=681,1488,980,1594 size=700x248
2026-12-02 15:37:30 UTC  CROP  P14 P14_c01.jpg scan_box=1219,1457,1554,1561 size=700x217
2026-12-02 15:37:30 UTC  CROP  P17 P17_c01.jpg scan_box=1247,1649,1560,1721 size=700x161
2026-12-02 15:37:30 UTC  CROP  P21 P21_c01.jpg scan_box=120,1879,487,2153 size=700x523
2026-12-02 15:37:30 UTC  CROP  P22 P22_c01.jpg scan_box=707,2017,1034,2290 size=700x584
2026-12-02 15:37:31 UTC  CROP  P23 P23_c01.jpg scan_box=714,2237,1608,2349 size=700x88
2026-12-02 15:37:31 UTC  CROP  P24 P24_c01.jpg scan_box=286,1317,868,1497 size=700x216 on=page.jpg
2026-12-02 15:37:31 UTC  CROP  P25 P25_c01.jpg scan_box=833,1267,1337,1418 size=700x210 on=G03
2026-12-02 15:37:31 UTC  CROP  P25 P25_c02.jpg scan_box=1222,1261,1666,1415 size=700x243 on=G03
2026-12-02 15:38:25 UTC  CROP  P21 P21_c02.jpg scan_box=381,1864,890,2023 size=700x219
2026-12-02 15:39:14 UTC  READINGS  places=14 letters=16 seen_sha256=c360524f9b01e2363dd5afc7746514b3009383835aca708ef198cec3debf8327
2026-12-02 15:43:07 UTC  APPLY  places=14 changed=9 page_sha256=f2ac72c45183908a91fe8c65413bd69d230855e4f8a1389f995376cea116d6fb answers_sha256=a57e5db1211c684b9a65d16849d72f83e123631517baff4b7ea417668acfeebb unknown_commands=0
2026-12-02 15:43:08 UTC  DONE  all conditions hold
```
