# How the run worked: Q148s_04_148_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_04_148_050

Page: cote 148, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 15:55:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:15 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=29
2026-12-02 15:51:21 UTC  CROP  P01 P01_c01.jpg scan_box=263,358,559,463 size=700x248
2026-12-02 15:51:22 UTC  CROP  P02 P02_c01.jpg scan_box=468,450,942,553 size=700x152
2026-12-02 15:51:22 UTC  CROP  P03 P03_c01.jpg scan_box=534,528,1104,710 size=700x224
2026-12-02 15:51:22 UTC  CROP  P05 P05_c01.jpg scan_box=1366,667,1640,744 size=700x197
2026-12-02 15:51:22 UTC  CROP  P06 P06_c01.jpg scan_box=258,708,1059,831 size=700x107
2026-12-02 15:51:22 UTC  CROP  P07 P07_c01.jpg scan_box=278,757,910,927 size=700x188
2026-12-02 15:51:22 UTC  CROP  P09 P09_c01.jpg scan_box=1220,857,1651,915 size=700x94
2026-12-02 15:51:22 UTC  CROP  P11 P11_c01.jpg scan_box=652,895,1622,993 size=700x71
2026-12-02 15:51:23 UTC  CROP  P15 P15_c01.jpg scan_box=747,1077,1267,1177 size=700x135
2026-12-02 15:51:23 UTC  CROP  P16 P16_c01.jpg scan_box=578,1338,1106,1544 size=700x273
2026-12-02 15:51:23 UTC  CROP  P17 P17_c01.jpg scan_box=580,1714,886,1807 size=700x213
2026-12-02 15:51:23 UTC  CROP  P18 P18_c01.jpg scan_box=843,1741,1034,1823 size=700x301
2026-12-02 15:51:23 UTC  CROP  P19 P19_c01.jpg scan_box=921,1807,1131,1902 size=700x317
2026-12-02 15:51:23 UTC  CROP  P19 P19_c02.jpg scan_box=1117,1799,1258,1921 size=700x606
2026-12-02 15:51:24 UTC  CROP  P23 P23_c01.jpg scan_box=1022,2006,1524,2082 size=700x106
2026-12-02 15:51:24 UTC  CROP  P25 P25_c01.jpg scan_box=1088,2046,1574,2116 size=700x101
2026-12-02 15:51:24 UTC  CROP  P27 P27_c01.jpg scan_box=522,2073,1146,2210 size=700x154
2026-12-02 15:51:24 UTC  CROP  P29 P29_c01.jpg scan_box=365,2179,954,2275 size=700x114
2026-12-02 15:51:24 UTC  CROP  X01 X01_c01.jpg scan_box=544,2255,1059,2329 size=700x101 on=G05
2026-12-02 15:52:43 UTC  READINGS  places=17 letters=19 seen_sha256=76d906d14b0fd0ef9b54072e5d99a9d8b6bb0f6d61e42bcbf7ab0b808f65eab0
2026-12-02 15:54:14 UTC  CROP  P18 P18_c02.jpg scan_box=247,1817,856,1948 size=700x151
2026-12-02 15:55:33 UTC  APPLY  places=17 changed=10 page_sha256=76fd50b899a3ae15c0f34b376e1efeb68d0812263d493eedf0e06bb7eb35181e answers_sha256=6b324a5968ec8a9d2bb31fe94c16df85ba73a6ab6f3c74801724173f9e5bab9c unknown_commands=0
2026-12-02 15:55:33 UTC  DONE  all conditions hold
```
