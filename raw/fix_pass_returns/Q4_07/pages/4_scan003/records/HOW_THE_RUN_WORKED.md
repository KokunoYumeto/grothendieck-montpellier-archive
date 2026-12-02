# How the run worked: Q4_07_4_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_07_4_003

Page: cote 4, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-02 11:38:29 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=20
2026-12-02 11:40:35 UTC  CROP  P04 P04_c01.jpg scan_box=1552,393,1668,452 size=700x356
2026-12-02 11:40:35 UTC  CROP  P05 P05_c01.jpg scan_box=1557,466,1670,520 size=700x335
2026-12-02 11:40:35 UTC  CROP  P06 P06_c01.jpg scan_box=600,607,687,680 size=700x587
2026-12-02 11:40:35 UTC  CROP  P06 P06_c02.jpg scan_box=777,582,953,689 size=700x426
2026-12-02 11:40:36 UTC  CROP  P07 P07_c01.jpg scan_box=1583,672,1671,738 size=700x525
2026-12-02 11:40:36 UTC  CROP  P08 P08_c01.jpg scan_box=466,753,541,800 size=700x439
2026-12-02 11:40:36 UTC  CROP  P09 P09_c01.jpg scan_box=978,756,1245,805 size=700x128
2026-12-02 11:40:36 UTC  CROP  P10 P10_c01.jpg scan_box=1038,809,1222,890 size=700x308
2026-12-02 11:40:36 UTC  CROP  P11 P11_c01.jpg scan_box=414,976,660,1091 size=700x327
2026-12-02 11:40:36 UTC  CROP  P12 P12_c01.jpg scan_box=678,972,771,1013 size=700x309
2026-12-02 11:40:37 UTC  CROP  P16 P16_c01.jpg scan_box=373,1330,813,1397 size=700x107
2026-12-02 11:40:37 UTC  CROP  P16 P16_c02.jpg scan_box=747,1394,919,1517 size=700x501
2026-12-02 11:40:37 UTC  CROP  P17 P17_c01.jpg scan_box=598,1522,861,1579 size=700x152
2026-12-02 11:40:37 UTC  CROP  P17 P17_c02.jpg scan_box=1294,1522,1547,1578 size=700x155
2026-12-02 11:40:37 UTC  CROP  P19 P19_c01.jpg scan_box=558,1665,721,1741 size=700x326
2026-12-02 11:40:37 UTC  CROP  P20 P20_c01.jpg scan_box=423,1738,652,1821 size=700x254
2026-12-02 11:40:38 UTC  CROP  P20 P20_c02.jpg scan_box=970,1741,1178,1815 size=700x249
2026-12-02 11:40:38 UTC  CROP  P20 P20_c03.jpg scan_box=555,1805,924,1877 size=700x137
2026-12-02 11:40:38 UTC  CROP  P21 P21_c01.jpg scan_box=461,1008,899,1055 size=700x75 on=G04
2026-12-02 11:40:38 UTC  CROP  P21 P21_c02.jpg scan_box=587,1040,1057,1139 size=700x147 on=G04
2026-12-02 11:40:38 UTC  CROP  P21 P21_c03.jpg scan_box=1002,1033,1570,1132 size=700x122 on=G04
2026-12-02 11:40:38 UTC  CROP  P22 P22_c01.jpg scan_box=30,1039,133,1386 size=208x700 on=page.jpg
2026-12-02 11:40:39 UTC  CROP  P22 P22_c02.jpg scan_box=30,479,137,1043 size=133x700 on=page.jpg
2026-12-02 11:40:39 UTC  CROP  P22 P22_c03.jpg scan_box=117,464,202,1591 size=53x700 on=page.jpg
2026-12-02 11:40:39 UTC  CROP  P24 P24_c01.jpg scan_box=0,1918,327,2139 size=700x473 on=page.jpg
2026-12-02 11:42:39 UTC  READINGS  places=18 letters=33 seen_sha256=6c716f43c46a081880810bea8de26a515bae686f1908a0e96e091ea902fdd63d
2026-12-02 11:45:51 UTC  APPLY  places=18 changed=11 page_sha256=513ac8413b950c88d1f3f7768f73e65d57627107af213c4b4230753a75d69146 answers_sha256=f94068cef27658203bd29be113fc8a15713bb9758bac8c0d1d6a688663a5b16e unknown_commands=0
2026-12-02 11:45:51 UTC  DONE  all conditions hold
2026-12-02 12:18:15 UTC  DONE  all conditions hold
```
