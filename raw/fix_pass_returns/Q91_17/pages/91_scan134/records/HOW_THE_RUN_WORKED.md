# How the run worked: Q91_17_91_134

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_17_91_134

Page: cote 91, scan 134. Written by tools/done.py from out/progress.log, 2026-12-02 13:01:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:43:01 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=26
2026-12-02 12:44:32 UTC  CROP  P02 P02_c01.jpg scan_box=618,160,773,246 size=700x388
2026-12-02 12:44:32 UTC  CROP  P02 P02_c02.jpg scan_box=780,157,1045,254 size=700x256
2026-12-02 12:44:32 UTC  CROP  P03 P03_c01.jpg scan_box=611,350,980,472 size=700x231
2026-12-02 12:44:32 UTC  CROP  P04 P04_c01.jpg scan_box=422,452,503,549 size=585x700
2026-12-02 12:44:33 UTC  CROP  P06 P06_c01.jpg scan_box=518,564,879,632 size=700x132
2026-12-02 12:44:33 UTC  CROP  P06 P06_c02.jpg scan_box=780,617,1002,699 size=700x259
2026-12-02 12:44:33 UTC  CROP  P07 P07_c01.jpg scan_box=1285,522,1475,605 size=700x306
2026-12-02 12:44:34 UTC  CROP  P08 P08_c01.jpg scan_box=1359,593,1446,655 size=700x499
2026-12-02 12:44:34 UTC  CROP  P09 P09_c01.jpg scan_box=1477,587,1577,649 size=700x434
2026-12-02 12:44:34 UTC  CROP  P12 P12_c01.jpg scan_box=696,711,854,777 size=700x292
2026-12-02 12:44:34 UTC  CROP  P14 P14_c01.jpg scan_box=1380,697,1623,773 size=700x219
2026-12-02 12:44:34 UTC  CROP  P16 P16_c01.jpg scan_box=566,899,890,990 size=700x197
2026-12-02 12:44:35 UTC  CROP  P19 P19_c01.jpg scan_box=361,1111,620,1203 size=700x249
2026-12-02 12:44:35 UTC  CROP  P21 P21_c01.jpg scan_box=509,1215,1035,1319 size=700x138
2026-12-02 12:44:35 UTC  CROP  P24 P24_c01.jpg scan_box=628,1772,991,1895 size=700x237
2026-12-02 12:44:35 UTC  CROP  P25 P25_c01.jpg scan_box=752,1893,929,1985 size=700x364
2026-12-02 12:44:36 UTC  CROP  P28 P28_c01.jpg scan_box=42,378,338,537 size=700x376 on=G01
2026-12-02 12:44:36 UTC  CROP  X01 X01_c01.jpg scan_box=1357,79,1647,160 size=700x196 on=G01
2026-12-02 12:47:05 UTC  CROP  P24 P24_c02.jpg scan_box=747,1828,855,1875 size=700x305
2026-12-02 12:47:05 UTC  CROP  P28 P28_c02.jpg scan_box=243,472,332,538 size=700x519 on=G01
2026-12-02 12:47:44 UTC  READINGS  places=15 letters=29 seen_sha256=0ec456df2dc04be8db9e0b7b8c5129ad2951c85d431f4d134aca99678d5e3676
2026-12-02 12:50:55 UTC  CROP  P18 P18_c01.jpg scan_box=1168,981,1538,1073 size=700x174 on=G03
2026-12-02 12:52:40 UTC  APPLY  places=15 changed=10 page_sha256=35a8e9430c4b0f299da47f886c6ab73049e64e42dbf377b7b38d8548e9c96444 answers_sha256=c810a5818849a64ac220308cf54d3e98a0ae1f375b10ec4643d57600311f52fa unknown_commands=0
2026-12-02 12:52:40 UTC  DONE  all conditions hold
2026-12-02 12:55:09 UTC  APPLY  places=15 changed=10 page_sha256=35a8e9430c4b0f299da47f886c6ab73049e64e42dbf377b7b38d8548e9c96444 answers_sha256=c810a5818849a64ac220308cf54d3e98a0ae1f375b10ec4643d57600311f52fa unknown_commands=0
2026-12-02 12:55:09 UTC  DONE  all conditions hold
2026-12-02 13:01:47 UTC  DONE  all conditions hold
```
