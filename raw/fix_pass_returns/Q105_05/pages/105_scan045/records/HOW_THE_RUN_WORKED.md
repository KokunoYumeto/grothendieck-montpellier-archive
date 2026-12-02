# How the run worked: Q105_05_105_045

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_05_105_045

Page: cote 105, scan 45. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:52 UTC.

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
| a letter | 6 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:34 UTC  PLACES  places=14 pictures=3 his=0 placed_by_map=20
2026-12-02 11:40:48 UTC  CROP  P01 P01_c01.jpg scan_box=365,166,610,270 size=700x297
2026-12-02 11:40:48 UTC  CROP  P02 P02_c01.jpg scan_box=694,358,798,448 size=700x606
2026-12-02 11:40:48 UTC  CROP  P03 P03_c01.jpg scan_box=238,658,378,738 size=700x400
2026-12-02 11:40:48 UTC  CROP  P06 P06_c01.jpg scan_box=407,819,798,911 size=700x165
2026-12-02 11:40:48 UTC  CROP  P07 P07_c01.jpg scan_box=574,847,1088,931 size=700x114
2026-12-02 11:40:48 UTC  CROP  P08 P08_c01.jpg scan_box=1059,944,1327,1077 size=700x347
2026-12-02 11:40:49 UTC  CROP  P11 P11_c01.jpg scan_box=914,1457,1184,1543 size=700x223 on=G03
2026-12-02 11:40:49 UTC  CROP  P12 P12_c01.jpg scan_box=1179,1523,1307,1597 size=700x405
2026-12-02 11:40:49 UTC  CROP  P14 P14_c01.jpg scan_box=693,1721,778,1811 size=661x700
2026-12-02 11:40:49 UTC  CROP  P15 P15_c01.jpg scan_box=233,1830,338,1921 size=700x607
2026-12-02 11:40:49 UTC  CROP  P16 P16_c01.jpg scan_box=714,1790,917,1876 size=700x297
2026-12-02 11:40:49 UTC  CROP  P17 P17_c01.jpg scan_box=1034,1777,1245,1875 size=700x325
2026-12-02 11:40:50 UTC  CROP  P18 P18_c01.jpg scan_box=734,1856,882,1963 size=700x506
2026-12-02 11:40:50 UTC  CROP  P20 P20_c01.jpg scan_box=743,1916,1095,2000 size=700x167
2026-12-02 11:40:50 UTC  CROP  P20 P20_c02.jpg scan_box=763,1985,1098,2145 size=700x334
2026-12-02 11:42:20 UTC  READINGS  places=14 letters=28 seen_sha256=a28b22358646f8864867324bc1abd5c299bcffa72a954f15112197ce49f14930
2026-12-02 11:44:27 UTC  CROP  P02 P02_c02.jpg scan_box=238,436,327,521 size=700x669
2026-12-02 11:44:27 UTC  CROP  X01 X01_c01.jpg scan_box=668,1593,849,1702 size=700x422 on=G03
2026-12-02 11:44:27 UTC  CROP  P20 P20_c03.jpg scan_box=785,1986,926,2082 size=700x477
2026-12-02 11:46:50 UTC  APPLY  places=14 changed=9 page_sha256=f063c6eaa4e4137ea752736c17f36f213dca42e2e1a5c9464305e0131cc1e84e answers_sha256=a8b3c7105d4583c491ede42cf7b258e2b9fecf51a1025862b4e8b704ec34c913 unknown_commands=0
2026-12-02 11:46:50 UTC  DONE  all conditions hold
2026-12-02 12:07:52 UTC  DONE  all conditions hold
```
