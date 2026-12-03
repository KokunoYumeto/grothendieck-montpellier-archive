# How the run worked: Q157x5a_23_157-5_641

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_23_157-5_641

Page: cote 157-5, scan 641. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:35:17 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=17
2026-12-03 18:35:55 UTC  CROP  P05 P05_c01.jpg scan_box=532,534,637,607 size=700x487
2026-12-03 18:35:55 UTC  CROP  P06 P06_c01.jpg scan_box=609,724,724,794 size=700x426
2026-12-03 18:35:55 UTC  CROP  P11 P11_c01.jpg scan_box=856,1403,1000,1474 size=700x345
2026-12-03 18:35:55 UTC  CROP  P12 P12_c01.jpg scan_box=972,1360,1590,1532 size=700x195
2026-12-03 18:35:56 UTC  CROP  P13 P13_c01.jpg scan_box=328,1694,522,1838 size=700x520
2026-12-03 18:35:56 UTC  CROP  P17 P17_c01.jpg scan_box=1506,2136,1660,2220 size=700x382
2026-12-03 18:35:56 UTC  CROP  X01 X01_c01.jpg scan_box=1002,826,1135,859 size=700x174 on=G02
2026-12-03 18:35:56 UTC  CROP  P14 P14_c01.jpg scan_box=803,1817,969,1898 size=700x342
2026-12-03 18:36:33 UTC  READINGS  places=6 letters=6 seen_sha256=f1235cf94fefaf485e818c7d551e8cb841df36968de53d14ab0bc35f8813e70d
2026-12-03 18:37:38 UTC  CROP  P05 P05_c02.jpg scan_box=933,543,1043,594 size=700x325
2026-12-03 18:38:02 UTC  APPLY  places=6 changed=4 page_sha256=d1f2348b9e6d52b1b25b69b03a4aaca25729009b74534acdc47751a00af492d8 answers_sha256=2ad7569a5c45ed24d5bc9108e90d2866b5b4926abf35c118fa157ae00fb203c8 unknown_commands=0
2026-12-03 18:38:02 UTC  DONE  all conditions hold
2026-12-03 18:50:23 UTC  DONE  all conditions hold
```
