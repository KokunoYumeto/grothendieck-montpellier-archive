# How the run worked: Q60_03_60_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_03_60_053

Page: cote 60, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| changed, without a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: P01 (none (G01 x0.71)).

## The log

```
2026-12-02 12:32:58 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=11
2026-12-02 12:34:40 UTC  CROP  P02 P02_c01.jpg scan_box=749,204,1127,351 size=700x272
2026-12-02 12:34:40 UTC  CROP  P03 P03_c01.jpg scan_box=159,461,385,576 size=700x356
2026-12-02 12:34:40 UTC  CROP  P03 P03_c02.jpg scan_box=691,422,1166,570 size=700x218
2026-12-02 12:34:41 UTC  CROP  P03 P03_c03.jpg scan_box=1225,716,1667,868 size=700x241 on=G02
2026-12-02 12:34:41 UTC  CROP  P04 P04_c01.jpg scan_box=961,873,1050,969 size=649x700
2026-12-02 12:34:41 UTC  CROP  P05 P05_c01.jpg scan_box=1210,982,1435,1097 size=700x358
2026-12-02 12:34:41 UTC  CROP  P06 P06_c01.jpg scan_box=322,1130,642,1209 size=700x173
2026-12-02 12:34:41 UTC  CROP  P07 P07_c01.jpg scan_box=872,1109,1156,1190 size=700x200
2026-12-02 12:34:42 UTC  CROP  P08 P08_c01.jpg scan_box=1353,1097,1492,1172 size=700x378
2026-12-02 12:34:42 UTC  CROP  P09 P09_c01.jpg scan_box=1045,1254,1338,1380 size=700x301 on=G02
2026-12-02 12:34:42 UTC  CROP  P10 P10_c01.jpg scan_box=459,1478,893,1609 size=700x211
2026-12-02 12:34:42 UTC  CROP  P10 P10_c02.jpg scan_box=910,1454,1448,1589 size=700x176
2026-12-02 12:34:42 UTC  CROP  P11 P11_c01.jpg scan_box=507,1807,794,1941 size=700x327
2026-12-02 12:34:42 UTC  CROP  P11 P11_c02.jpg scan_box=378,1945,816,2113 size=700x268
2026-12-02 12:36:03 UTC  CROP  P11 P11_c03.jpg scan_box=818,1777,1161,1903 size=700x257
2026-12-02 12:36:49 UTC  READINGS  places=14 letters=23 seen_sha256=a71f864bb67a8f327fb30e8d34fefb9bbb096b89bb7bff2bf2bcd9614f65e2b4
2026-12-02 12:38:15 UTC  CROP  P05 P05_c02.jpg scan_box=447,997,755,1108 size=700x252
2026-12-02 12:38:15 UTC  CROP  P12 P12_c01.jpg scan_box=1378,248,1616,401 size=700x450 on=G01
2026-12-02 12:38:16 UTC  CROP  P13 P13_c01.jpg scan_box=96,1526,332,1771 size=674x700 on=G03
2026-12-02 12:41:36 UTC  APPLY  places=14 changed=13 page_sha256=d133cb248adcfa8eadd57d4b4948df4e982ad9c2e366c2f774091fd6cdf6e881 answers_sha256=eacf340e0097868170652d67f3dcea511bf0c219c1b05174fa0f82f91b1eb778 unknown_commands=0
2026-12-02 12:41:36 UTC  DONE  all conditions hold
2026-12-02 12:57:44 UTC  DONE  all conditions hold
```
