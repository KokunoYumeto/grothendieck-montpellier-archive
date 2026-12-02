# How the run worked: Q148s_05_148_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_05_148_056

Page: cote 148, scan 56. Written by tools/done.py from out/progress.log, 2026-12-02 15:42:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:35:46 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=23
2026-12-02 15:37:36 UTC  CROP  P01 P01_c01.jpg scan_box=274,82,384,202 size=642x700
2026-12-02 15:37:37 UTC  CROP  P03 P03_c01.jpg scan_box=736,92,1255,202 size=700x148
2026-12-02 15:37:37 UTC  CROP  P04 P04_c01.jpg scan_box=304,389,849,504 size=700x148
2026-12-02 15:37:37 UTC  CROP  P07 P07_c01.jpg scan_box=969,545,1589,639 size=700x106
2026-12-02 15:37:37 UTC  CROP  P09 P09_c01.jpg scan_box=1161,677,1373,770 size=700x307
2026-12-02 15:37:37 UTC  CROP  P11 P11_c01.jpg scan_box=489,838,837,991 size=700x308
2026-12-02 15:37:38 UTC  CROP  P15 P15_c01.jpg scan_box=760,1335,1079,1454 size=700x261
2026-12-02 15:37:38 UTC  CROP  P16 P16_c01.jpg scan_box=654,1475,845,1566 size=700x334
2026-12-02 15:37:38 UTC  CROP  P17 P17_c01.jpg scan_box=905,1454,1051,1544 size=700x432
2026-12-02 15:37:38 UTC  CROP  P18 P18_c01.jpg scan_box=439,1557,832,1707 size=700x267
2026-12-02 15:37:38 UTC  CROP  P19 P19_c01.jpg scan_box=1359,1512,1531,1596 size=700x342
2026-12-02 15:37:38 UTC  CROP  P20 P20_c01.jpg scan_box=1097,1823,1329,1887 size=700x193
2026-12-02 15:37:39 UTC  CROP  P24 P24_c01.jpg scan_box=27,808,350,1064 size=700x555
2026-12-02 15:37:39 UTC  CROP  P25 P25_c01.jpg scan_box=27,1020,323,1429 size=507x700
2026-12-02 15:38:45 UTC  READINGS  places=14 letters=17 seen_sha256=de15839e434c50b3b347dee56064b11d20a416173c98bdf0a8d42c5d5edda893
2026-12-02 15:39:27 UTC  CROP  P17 P17_c02.jpg scan_box=720,1453,1068,1556 size=700x207
2026-12-02 15:39:27 UTC  CROP  P24 P24_c02.jpg scan_box=47,698,499,1041 size=700x531 on=page.jpg
2026-12-02 15:40:51 UTC  CROP  X01 X01_c01.jpg scan_box=667,788,793,880 size=700x511 on=G03
2026-12-02 15:42:00 UTC  APPLY  places=14 changed=7 page_sha256=a1815e1cfa541c50ce41dfe7416bb7f4898087ce76709c2223084ccfb225de1f answers_sha256=121f158664a2e3a8f90516c82b4fe1d8c38cdb215f8dd97d164614e5672ca0d8 unknown_commands=0
2026-12-02 15:42:00 UTC  DONE  all conditions hold
```
