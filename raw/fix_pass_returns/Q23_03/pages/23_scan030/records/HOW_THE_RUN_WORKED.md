# How the run worked: Q23_03_23_030

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_03_23_030

Page: cote 23, scan 30. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:22:29 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=14
2026-12-02 12:23:37 UTC  CROP  P01 P01_c01.jpg scan_box=124,101,405,241 size=700x349
2026-12-02 12:23:37 UTC  CROP  P02 P02_c01.jpg scan_box=133,275,335,405 size=700x450
2026-12-02 12:23:37 UTC  CROP  P02 P02_c02.jpg scan_box=792,127,994,371 size=580x700
2026-12-02 12:23:38 UTC  CROP  P03 P03_c01.jpg scan_box=201,486,550,640 size=700x309
2026-12-02 12:23:38 UTC  CROP  P04 P04_c01.jpg scan_box=186,788,503,985 size=700x435
2026-12-02 12:23:38 UTC  CROP  P05 P05_c01.jpg scan_box=528,1046,613,1121 size=700x618
2026-12-02 12:23:38 UTC  CROP  P06 P06_c01.jpg scan_box=202,1126,483,1413 size=685x700
2026-12-02 12:23:39 UTC  CROP  P07 P07_c01.jpg scan_box=702,1090,1009,1212 size=700x278
2026-12-02 12:23:39 UTC  CROP  P08 P08_c01.jpg scan_box=559,1200,1038,1423 size=700x326
2026-12-02 12:23:39 UTC  CROP  P09 P09_c01.jpg scan_box=1129,1189,1387,1411 size=700x602
2026-12-02 12:23:39 UTC  CROP  P10 P10_c01.jpg scan_box=1445,1229,1654,1338 size=700x365
2026-12-02 12:23:39 UTC  CROP  P11 P11_c01.jpg scan_box=385,1548,552,1651 size=700x432
2026-12-02 12:23:40 UTC  CROP  P12 P12_c01.jpg scan_box=265,1732,534,1955 size=700x580 on=G04
2026-12-02 12:23:40 UTC  CROP  P13 P13_c01.jpg scan_box=642,1690,1006,1774 size=700x162
2026-12-02 12:23:40 UTC  CROP  P13 P13_c02.jpg scan_box=616,1886,957,1963 size=700x158
2026-12-02 12:23:40 UTC  CROP  P14 P14_c01.jpg scan_box=1089,1683,1442,1859 size=700x349
2026-12-02 12:25:13 UTC  CROP  P01 P01_c02.jpg scan_box=705,117,1217,224 size=700x146
2026-12-02 12:25:13 UTC  CROP  P13 P13_c03.jpg scan_box=686,1699,882,1770 size=700x254
2026-12-02 12:25:13 UTC  CROP  P14 P14_c02.jpg scan_box=1362,1787,1429,1854 size=700x700
2026-12-02 12:26:11 UTC  READINGS  places=14 letters=28 seen_sha256=1c9f65b5e83a888ec8d0cff7dae8dce4b1e64568fd428fe788b880c5f5c537c7
2026-12-02 12:29:42 UTC  APPLY  places=14 changed=6 page_sha256=59a8707982e8b4f38c4f02df689637011cc2ac4eec7e510d5ac29cbe543f4a1d answers_sha256=24e894faccac7932d517b8d0936cee866569ff512ccadc63aecbeafa1e25d247 unknown_commands=0
2026-12-02 12:29:42 UTC  DONE  all conditions hold
2026-12-02 12:42:48 UTC  APPLY  places=14 changed=6 page_sha256=59a8707982e8b4f38c4f02df689637011cc2ac4eec7e510d5ac29cbe543f4a1d answers_sha256=d87dedccd0a51712bc9a210cdde02f2481c53d0b0eda9c1df2745824dd9dc2bf unknown_commands=0
2026-12-02 12:42:48 UTC  DONE  all conditions hold
2026-12-02 12:44:04 UTC  DONE  all conditions hold
```
