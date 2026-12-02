# How the run worked: Q73_01_73_002

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q73_01_73_002

Page: cote 73, scan 2. Written by tools/done.py from out/progress.log, 2026-12-02 12:12:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 32 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 35 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

32 places listed.

| by choice | places |
|---|---|
| a letter | 27 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 4 |
| STROKE | 27 |

| confidence | places |
|---|---|
| high | 29 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 28 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:41:04 UTC  PLACES  places=32 pictures=4 his=0 placed_by_map=4
2026-12-02 11:42:23 UTC  CROP  P01 P01_c01.jpg scan_box=1213,172,1618,305 size=700x230
2026-12-02 11:42:24 UTC  CROP  P01 P01_c02.jpg scan_box=769,308,1191,393 size=700x141
2026-12-02 11:42:24 UTC  CROP  P02 P02_c01.jpg scan_box=253,650,309,697 size=700x588
2026-12-02 11:42:25 UTC  CROP  P03 P03_c01.jpg scan_box=362,472,411,535 size=544x700
2026-12-02 11:42:25 UTC  CROP  P04 P04_c01.jpg scan_box=108,536,175,601 size=700x679
2026-12-02 11:42:25 UTC  CROP  P05 P05_c01.jpg scan_box=184,313,266,373 size=700x512
2026-12-02 11:42:25 UTC  CROP  P06 P06_c01.jpg scan_box=159,691,204,733 size=700x653
2026-12-02 11:42:26 UTC  CROP  P07 P07_c01.jpg scan_box=336,600,389,663 size=589x700
2026-12-02 11:42:26 UTC  CROP  P08 P08_c01.jpg scan_box=366,398,431,456 size=700x625
2026-12-02 11:42:26 UTC  CROP  P09 P09_c01.jpg scan_box=148,400,245,452 size=700x375
2026-12-02 11:42:26 UTC  CROP  P10 P10_c01.jpg scan_box=274,284,340,335 size=700x541
2026-12-02 11:42:27 UTC  CROP  P11 P11_c01.jpg scan_box=603,451,1144,582 size=700x170
2026-12-02 11:42:27 UTC  CROP  P11 P11_c02.jpg scan_box=1325,410,1616,688 size=700x669
2026-12-02 11:42:27 UTC  CROP  P13 P13_c01.jpg scan_box=173,1014,234,1082 size=628x700
2026-12-02 11:42:27 UTC  CROP  P15 P15_c01.jpg scan_box=406,1001,456,1073 size=486x700
2026-12-02 11:42:27 UTC  CROP  P16 P16_c01.jpg scan_box=547,988,679,1055 size=700x355
2026-12-02 11:42:27 UTC  CROP  P18 P18_c01.jpg scan_box=299,1012,358,1073 size=677x700
2026-12-02 11:42:28 UTC  CROP  P20 P20_c01.jpg scan_box=479,1002,540,1066 size=667x700
2026-12-02 11:42:28 UTC  CROP  P21 P21_c01.jpg scan_box=482,1001,543,1066 size=657x700
2026-12-02 11:42:28 UTC  CROP  P22 P22_c01.jpg scan_box=305,1050,453,1133 size=700x393
2026-12-02 11:42:28 UTC  CROP  P23 P23_c01.jpg scan_box=308,1055,450,1136 size=700x399
2026-12-02 11:42:28 UTC  CROP  P24 P24_c01.jpg scan_box=926,873,988,943 size=620x700
2026-12-02 11:42:29 UTC  CROP  P25 P25_c01.jpg scan_box=472,1261,591,1337 size=700x447
2026-12-02 11:42:29 UTC  CROP  P25 P25_c02.jpg scan_box=651,1192,744,1342 size=434x700
2026-12-02 11:42:29 UTC  CROP  P26 P26_c01.jpg scan_box=982,1453,1067,1521 size=700x560
2026-12-02 11:42:29 UTC  CROP  P27 P27_c01.jpg scan_box=347,1533,400,1582 size=700x647
2026-12-02 11:42:29 UTC  CROP  P28 P28_c01.jpg scan_box=702,1531,753,1600 size=517x700
2026-12-02 11:42:30 UTC  CROP  P30 P30_c01.jpg scan_box=441,1577,675,1635 size=700x174
2026-12-02 11:42:30 UTC  CROP  P32 P32_c01.jpg scan_box=283,1741,381,1798 size=700x407
2026-12-02 11:42:30 UTC  CROP  P33 P33_c01.jpg scan_box=450,1773,551,1834 size=700x423
2026-12-02 11:42:30 UTC  CROP  P34 P34_c01.jpg scan_box=257,1858,348,1912 size=700x415
2026-12-02 11:42:31 UTC  CROP  P35 P35_c01.jpg scan_box=412,1700,506,1746 size=700x343
2026-12-02 11:42:31 UTC  CROP  P36 P36_c01.jpg scan_box=384,1819,429,1892 size=432x700
2026-12-02 11:42:31 UTC  CROP  P37 P37_c01.jpg scan_box=370,1871,416,1939 size=474x700
2026-12-02 11:42:31 UTC  CROP  P38 P38_c01.jpg scan_box=454,1863,562,1926 size=700x408
2026-12-02 11:44:12 UTC  READINGS  places=32 letters=64 seen_sha256=685eda88b419e69ae74aac76121e9d885a71231672fbeb1dba5e4caa59695f87
2026-12-02 11:47:20 UTC  APPLY  places=32 changed=4 page_sha256=377447a351e743c0d160a6ae20628423fcfb22b9653bd96c654a578c96bd4706 answers_sha256=dd8c8dfff09ad5413d11358af6013dc927d186ad6c5d23ab67acdb3e0a1d3b41 unknown_commands=0
2026-12-02 11:47:21 UTC  DONE  all conditions hold
2026-12-02 12:12:26 UTC  DONE  all conditions hold
```
