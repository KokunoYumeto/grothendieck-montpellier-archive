# How the run worked: Q9_19_9_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_19_9_008

Page: cote 9, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 8 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:57 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=17
2026-12-02 12:36:45 UTC  CROP  P02 P02_c01.jpg scan_box=243,212,936,324 size=700x113
2026-12-02 12:36:45 UTC  CROP  P02 P02_c02.jpg scan_box=1015,248,1381,406 size=700x302
2026-12-02 12:36:45 UTC  CROP  P03 P03_c01.jpg scan_box=1452,214,1772,382 size=700x368
2026-12-02 12:36:45 UTC  CROP  P04 P04_c01.jpg scan_box=593,396,856,485 size=700x237
2026-12-02 12:36:45 UTC  CROP  P05 P05_c01.jpg scan_box=509,544,836,681 size=700x293
2026-12-02 12:36:46 UTC  CROP  P05 P05_c02.jpg scan_box=505,679,772,859 size=700x472
2026-12-02 12:36:46 UTC  CROP  P05 P05_c03.jpg scan_box=939,632,1386,704 size=700x113
2026-12-02 12:36:46 UTC  CROP  P06 P06_c01.jpg scan_box=290,957,855,1087 size=700x161
2026-12-02 12:36:46 UTC  CROP  P07 P07_c01.jpg scan_box=962,980,1548,1072 size=700x110
2026-12-02 12:36:46 UTC  CROP  P08 P08_c01.jpg scan_box=475,1145,884,1229 size=700x144 on=G04
2026-12-02 12:36:47 UTC  CROP  P09 P09_c01.jpg scan_box=1065,1231,1318,1318 size=700x241
2026-12-02 12:36:47 UTC  CROP  P10 P10_c01.jpg scan_box=306,1265,890,1358 size=700x111
2026-12-02 12:36:47 UTC  CROP  P11 P11_c01.jpg scan_box=302,1543,891,1693 size=700x178
2026-12-02 12:36:47 UTC  CROP  P11 P11_c02.jpg scan_box=182,1376,595,1546 size=700x288
2026-12-02 12:36:47 UTC  CROP  P12 P12_c01.jpg scan_box=138,1721,486,1957 size=700x475
2026-12-02 12:36:48 UTC  CROP  P12 P12_c02.jpg scan_box=604,1725,874,1952 size=700x589
2026-12-02 12:36:48 UTC  CROP  P13 P13_c01.jpg scan_box=391,1946,502,2012 size=700x416
2026-12-02 12:36:48 UTC  CROP  P14 P14_c01.jpg scan_box=903,1901,1093,1968 size=700x247
2026-12-02 12:36:48 UTC  CROP  P15 P15_c01.jpg scan_box=1218,1895,1534,1965 size=700x155
2026-12-02 12:36:49 UTC  CROP  P16 P16_c01.jpg scan_box=274,2055,582,2187 size=700x300
2026-12-02 12:36:49 UTC  CROP  P16 P16_c02.jpg scan_box=642,2019,977,2214 size=700x407
2026-12-02 12:36:49 UTC  CROP  P17 P17_c01.jpg scan_box=1058,2023,1393,2093 size=700x146 on=G07
2026-12-02 12:36:49 UTC  CROP  P18 P18_c01.jpg scan_box=1075,2123,1346,2227 size=700x269
2026-12-02 12:36:49 UTC  CROP  P19 P19_c01.jpg scan_box=1115,774,1753,947 size=700x190 on=G03
2026-12-02 12:36:50 UTC  CROP  P20 P20_c01.jpg scan_box=1230,1301,1782,1434 size=700x169 on=G05
2026-12-02 12:40:05 UTC  READINGS  places=19 letters=38 seen_sha256=a85602aeec8e37f545de18fc7d93af918f98d8aaa0b2f6e1de2740663a933d06
2026-12-02 12:43:04 UTC  CROP  P03 P03_c02.jpg scan_box=1168,306,1376,366 size=700x202 on=G01
2026-12-02 12:43:04 UTC  CROP  P05 P05_c04.jpg scan_box=634,641,743,728 size=700x559
2026-12-02 12:43:04 UTC  CROP  P06 P06_c02.jpg scan_box=551,1020,622,1089 size=700x680
2026-12-02 12:43:04 UTC  CROP  P19 P19_c02.jpg scan_box=1664,879,1759,949 size=700x516 on=G03
2026-12-02 12:43:04 UTC  CROP  X01 X01_c01.jpg scan_box=518,1269,710,1331 size=700x226 on=G04
2026-12-02 12:47:17 UTC  APPLY  places=19 changed=13 page_sha256=412b947821bcc24dea998caf39abbbabe9399ae906e60fc5d08c52d3c41ce913 answers_sha256=a7bd76e474f0ada45c9521dc67325f11ead209563503e77fa116ac7aa31a3a09 unknown_commands=2
2026-12-02 12:47:17 UTC  DONE  all conditions hold
2026-12-02 12:48:35 UTC  DONE  all conditions hold
2026-12-02 12:59:09 UTC  DONE  all conditions hold
```
