# How the run worked: Q19_03_19_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_03_19_014

Page: cote 19, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 28 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

28 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 7 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 19 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: P11 (none (G02 x0.89)).

## The log

```
2026-12-02 08:18:30 UTC  PLACES  places=28 pictures=5 his=0 placed_by_map=35
2026-12-02 08:26:28 UTC  CROP  P01 P01_c01.jpg scan_box=147,62,359,129 size=700x221
2026-12-02 08:26:28 UTC  CROP  P03 P03_c01.jpg scan_box=156,127,326,204 size=700x317
2026-12-02 08:26:28 UTC  CROP  P04 P04_c01.jpg scan_box=678,130,861,188 size=700x222
2026-12-02 08:26:28 UTC  CROP  P05 P05_c01.jpg scan_box=626,299,926,379 size=700x187
2026-12-02 08:26:28 UTC  CROP  P06 P06_c01.jpg scan_box=185,442,370,498 size=700x212
2026-12-02 08:26:29 UTC  CROP  P08 P08_c01.jpg scan_box=510,434,632,492 size=700x333
2026-12-02 08:26:29 UTC  CROP  P09 P09_c01.jpg scan_box=750,423,978,492 size=700x212
2026-12-02 08:26:29 UTC  CROP  P10 P10_c01.jpg scan_box=665,490,1011,558 size=700x138
2026-12-02 08:26:29 UTC  CROP  P12 P12_c01.jpg scan_box=648,605,780,655 size=700x265
2026-12-02 08:26:29 UTC  CROP  P13 P13_c01.jpg scan_box=778,645,955,710 size=700x257
2026-12-02 08:26:29 UTC  CROP  P14 P14_c01.jpg scan_box=755,707,935,785 size=700x303
2026-12-02 08:26:29 UTC  CROP  P17 P17_c01.jpg scan_box=275,876,511,942 size=700x196
2026-12-02 08:26:30 UTC  CROP  P18 P18_c01.jpg scan_box=519,866,672,931 size=700x297
2026-12-02 08:26:30 UTC  CROP  P19 P19_c01.jpg scan_box=674,900,929,964 size=700x176
2026-12-02 08:26:30 UTC  CROP  P20 P20_c01.jpg scan_box=414,959,1015,1046 size=700x101
2026-12-02 08:26:30 UTC  CROP  P21 P21_c01.jpg scan_box=599,1031,714,1099 size=700x414
2026-12-02 08:26:30 UTC  CROP  P21 P21_c02.jpg scan_box=921,1030,1035,1176 size=547x700
2026-12-02 08:26:30 UTC  CROP  P22 P22_c01.jpg scan_box=1017,1233,1301,1296 size=700x155
2026-12-02 08:26:30 UTC  CROP  P24 P24_c01.jpg scan_box=834,1421,1074,1493 size=700x210
2026-12-02 08:26:31 UTC  CROP  P25 P25_c01.jpg scan_box=653,1512,1004,1594 size=700x164
2026-12-02 08:26:31 UTC  CROP  P26 P26_c01.jpg scan_box=306,1604,423,1672 size=700x407
2026-12-02 08:26:31 UTC  CROP  P29 P29_c01.jpg scan_box=1134,1687,1235,1756 size=700x478
2026-12-02 08:26:31 UTC  CROP  P30 P30_c01.jpg scan_box=1408,1681,1559,1751 size=700x325
2026-12-02 08:26:31 UTC  CROP  P34 P34_c01.jpg scan_box=1348,1749,1422,1812 size=700x596
2026-12-02 08:26:31 UTC  CROP  P36 P36_c01.jpg scan_box=393,1897,478,1969 size=700x593
2026-12-02 08:26:32 UTC  CROP  P37 P37_c01.jpg scan_box=53,160,466,279 size=700x202
2026-12-02 08:26:32 UTC  CROP  P38 P38_c01.jpg scan_box=1269,95,1464,210 size=700x413
2026-12-02 08:27:49 UTC  READINGS  places=28 letters=52 seen_sha256=ff97db306c657f273650a5de3577b53a4534ae010bb72c5befd3d074359567b9
2026-12-02 08:28:37 UTC  CROP  P38 P38_c02.jpg scan_box=275,164,466,256 size=700x337
2026-12-02 08:28:37 UTC  CROP  P14 P14_c02.jpg scan_box=1007,708,1324,777 size=700x152
2026-12-02 08:28:37 UTC  CROP  P21 P21_c03.jpg scan_box=600,1106,694,1176 size=700x521
2026-12-02 08:28:38 UTC  CROP  X01 X01_c01.jpg scan_box=618,1300,835,1366 size=700x213 on=G04
2026-12-02 08:30:58 UTC  APPLY  places=28 changed=12 page_sha256=8b413ad1c7fd2c10518478219f8e3d25b9dcf7aed259bffa6424043f48865d9b answers_sha256=e36920880ecb571520e0c5a441fa1e8fc00975918fd3b88a7ab6d4a230be1580 unknown_commands=0
2026-12-02 08:30:58 UTC  DONE  all conditions hold
2026-12-02 09:03:56 UTC  DONE  all conditions hold
```
