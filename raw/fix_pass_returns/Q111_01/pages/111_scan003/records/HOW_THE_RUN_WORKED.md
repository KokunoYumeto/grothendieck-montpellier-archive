# How the run worked: Q111_01_111_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_01_111_003

Page: cote 111, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 09:03:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:31:10 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=26
2026-12-02 08:32:06 UTC  CROP  P02 P02_c01.jpg scan_box=1538,270,1649,348 size=700x492
2026-12-02 08:32:06 UTC  CROP  P06 P06_c01.jpg scan_box=1540,557,1688,618 size=700x289
2026-12-02 08:32:06 UTC  CROP  P07 P07_c01.jpg scan_box=584,677,905,758 size=700x177
2026-12-02 08:32:06 UTC  CROP  P08 P08_c01.jpg scan_box=1324,706,1579,759 size=700x145
2026-12-02 08:32:06 UTC  CROP  P09 P09_c01.jpg scan_box=191,765,478,828 size=700x154
2026-12-02 08:32:07 UTC  CROP  P10 P10_c01.jpg scan_box=947,849,1228,911 size=700x154
2026-12-02 08:32:07 UTC  CROP  P11 P11_c01.jpg scan_box=1425,930,1554,981 size=700x277
2026-12-02 08:32:07 UTC  CROP  P12 P12_c01.jpg scan_box=1503,996,1691,1055 size=700x220
2026-12-02 08:32:07 UTC  CROP  P12 P12_c02.jpg scan_box=200,1062,360,1127 size=700x284
2026-12-02 08:32:07 UTC  CROP  P13 P13_c01.jpg scan_box=790,1060,1255,1126 size=700x99
2026-12-02 08:32:07 UTC  CROP  P14 P14_c01.jpg scan_box=1346,1060,1690,1120 size=700x122
2026-12-02 08:32:08 UTC  CROP  P15 P15_c01.jpg scan_box=890,1116,1270,1212 size=700x177
2026-12-02 08:32:08 UTC  CROP  P15 P15_c02.jpg scan_box=1233,1116,1655,1188 size=700x119
2026-12-02 08:32:08 UTC  CROP  P17 P17_c01.jpg scan_box=1084,1341,1151,1403 size=700x648
2026-12-02 08:32:08 UTC  CROP  P19 P19_c01.jpg scan_box=196,1482,335,1545 size=700x317
2026-12-02 08:32:08 UTC  CROP  P20 P20_c01.jpg scan_box=392,1493,967,1551 size=700x71
2026-12-02 08:32:08 UTC  CROP  P21 P21_c01.jpg scan_box=677,1568,851,1626 size=700x233
2026-12-02 08:32:09 UTC  CROP  P22 P22_c01.jpg scan_box=1110,1562,1330,1631 size=700x220
2026-12-02 08:32:09 UTC  CROP  P23 P23_c01.jpg scan_box=1108,1704,1173,1768 size=700x689
2026-12-02 08:32:09 UTC  CROP  P25 P25_c01.jpg scan_box=414,1980,476,2050 size=620x700
2026-12-02 08:32:09 UTC  CROP  P26 P26_c01.jpg scan_box=478,2001,803,2063 size=700x134
2026-12-02 08:32:48 UTC  READINGS  places=19 letters=36 seen_sha256=b2a2256fe5d0389141d652b6786c09b182ffff55d4a456670578004468e23d5b
2026-12-02 08:33:39 UTC  CROP  X01 X01_c01.jpg scan_box=1444,343,1649,412 size=700x236 on=G01
2026-12-02 08:33:39 UTC  CROP  X02 X02_c01.jpg scan_box=1182,1919,1418,1986 size=700x199 on=G06
2026-12-02 08:33:40 UTC  CROP  P15 P15_c03.jpg scan_box=1350,1126,1475,1176 size=700x280
2026-12-02 08:35:54 UTC  APPLY  places=19 changed=8 page_sha256=a99c6f27689da8616a449e96c9a51eb441e6a2e64cb28eca56e7fe63a9fd4896 answers_sha256=e601bd1d57f8aa22677aec8a4878e4da62bdc81ebdfeed7762c7db4a0f9800ca unknown_commands=0
2026-12-02 08:35:55 UTC  DONE  all conditions hold
2026-12-02 09:03:33 UTC  DONE  all conditions hold
```
