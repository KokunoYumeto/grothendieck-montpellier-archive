# How the run worked: Q14_04_14_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_04_14_061

Page: cote 14, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:55 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=16
2026-12-02 11:38:28 UTC  CROP  P01 P01_c01.jpg scan_box=686,78,814,142 size=700x350
2026-12-02 11:38:28 UTC  CROP  P02 P02_c01.jpg scan_box=1516,528,1675,624 size=700x423
2026-12-02 11:38:28 UTC  CROP  P03 P03_c01.jpg scan_box=947,639,1061,694 size=700x338
2026-12-02 11:38:28 UTC  CROP  P05 P05_c01.jpg scan_box=307,991,425,1052 size=700x362
2026-12-02 11:38:29 UTC  CROP  P05 P05_c02.jpg scan_box=572,969,679,1071 size=700x667
2026-12-02 11:38:29 UTC  CROP  P06 P06_c01.jpg scan_box=994,944,1143,1009 size=700x305
2026-12-02 11:38:29 UTC  CROP  P11 P11_c01.jpg scan_box=232,1439,706,1591 size=700x224
2026-12-02 11:38:29 UTC  CROP  P12 P12_c01.jpg scan_box=363,1629,699,1709 size=700x167
2026-12-02 11:38:29 UTC  CROP  P13 P13_c01.jpg scan_box=1015,1551,1158,1642 size=700x445
2026-12-02 11:38:30 UTC  CROP  P14 P14_c01.jpg scan_box=1334,1541,1582,1634 size=700x262
2026-12-02 11:38:30 UTC  CROP  P15 P15_c01.jpg scan_box=229,1749,348,1805 size=700x329
2026-12-02 11:38:30 UTC  CROP  P16 P16_c01.jpg scan_box=803,1877,1052,1967 size=700x253
2026-12-02 11:39:22 UTC  CROP  P06 P06_c02.jpg scan_box=973,954,1157,1043 size=700x339 on=G02
2026-12-02 11:40:25 UTC  READINGS  places=11 letters=22 seen_sha256=57101980d8e22368aacf2ad9291b7ef4bf33cfa34996cff8bf247c886fb102c9
2026-12-02 11:44:27 UTC  APPLY  places=11 changed=5 page_sha256=d1bbd66a80f6d9f88449ac1098e9a86cbe4654323f5cc333c54c5c03fda148c8 answers_sha256=2fef197a989efc104b839bdb8dc71b6317dcfaaf68079b430e32d531553ca2c6 unknown_commands=0
2026-12-02 11:44:27 UTC  DONE  all conditions hold
2026-12-02 12:19:08 UTC  DONE  all conditions hold
```
