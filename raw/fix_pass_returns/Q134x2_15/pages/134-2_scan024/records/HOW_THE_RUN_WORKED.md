# How the run worked: Q134x2_15_134-2_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_15_134-2_024

Page: cote 134-2, scan 24. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 13 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:37:22 UTC  PLACES  places=17 pictures=7 his=0 placed_by_map=55
2026-12-02 08:38:44 UTC  CROP  P01 P01_c01.jpg scan_box=668,35,757,108 size=700x574 on=page.jpg
2026-12-02 08:38:44 UTC  CROP  P02 P02_c01.jpg scan_box=701,128,980,179 size=700x128
2026-12-02 08:38:44 UTC  CROP  P06 P06_c01.jpg scan_box=1473,166,1534,240 size=577x700
2026-12-02 08:38:45 UTC  CROP  P07 P07_c01.jpg scan_box=1568,163,1637,241 size=619x700
2026-12-02 08:38:45 UTC  CROP  P08 P08_c01.jpg scan_box=518,268,834,340 size=700x159
2026-12-02 08:38:45 UTC  CROP  P10 P10_c01.jpg scan_box=529,454,709,503 size=700x191
2026-12-02 08:38:45 UTC  CROP  P15 P15_c01.jpg scan_box=1120,605,1296,655 size=700x199
2026-12-02 08:38:46 UTC  CROP  P16 P16_c01.jpg scan_box=1275,657,1363,707 size=700x398
2026-12-02 08:38:46 UTC  CROP  P18 P18_c01.jpg scan_box=1314,699,1398,754 size=700x458
2026-12-02 08:38:46 UTC  CROP  P38 P38_c01.jpg scan_box=320,1593,521,1647 size=700x188
2026-12-02 08:38:46 UTC  CROP  P43 P43_c01.jpg scan_box=1528,1744,1632,1800 size=700x377
2026-12-02 08:38:46 UTC  CROP  P47 P47_c01.jpg scan_box=1445,1800,1569,1855 size=700x310
2026-12-02 08:38:47 UTC  CROP  P50 P50_c01.jpg scan_box=200,2005,268,2077 size=661x700
2026-12-02 08:38:47 UTC  CROP  P51 P51_c01.jpg scan_box=689,2008,820,2067 size=700x315
2026-12-02 08:38:47 UTC  CROP  P52 P52_c01.jpg scan_box=1211,2016,1276,2067 size=700x549
2026-12-02 08:38:47 UTC  CROP  P56 P56_c01.jpg scan_box=26,129,206,299 size=700x661 on=G01
2026-12-02 08:38:48 UTC  CROP  P57 P57_c01.jpg scan_box=23,1947,265,2268 size=528x700 on=G07
2026-12-02 08:40:48 UTC  READINGS  places=17 letters=17 seen_sha256=563203ed368054137d2bb833c187f8c589a61bdcccd50906d54dcd21b06b731e
2026-12-02 08:42:07 UTC  CROP  X01 X01_c01.jpg scan_box=731,579,1072,662 size=700x170 on=G02
2026-12-02 08:42:07 UTC  CROP  X02 X02_c01.jpg scan_box=195,652,531,715 size=700x131 on=G03
2026-12-02 08:43:35 UTC  APPLY  places=17 changed=17 page_sha256=0a3e6d536d44f4506743b178070962e79ee4d01e7b1d655a85de7ce136eeba87 answers_sha256=2bde4f000fce07971bca7b2cee4af8d5e3eac20d2db769fabbecd00e5961f1d4 unknown_commands=0
2026-12-02 08:43:35 UTC  DONE  all conditions hold
2026-12-02 09:07:40 UTC  DONE  all conditions hold
```
