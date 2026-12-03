# How the run worked: Q156x9_15_156-9_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_15_156-9_072

Page: cote 156-9, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 11:52:34 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 7 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:46:24 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=19
2026-12-03 11:47:43 UTC  CROP  P01 P01_c01.jpg scan_box=500,132,896,199 size=700x118
2026-12-03 11:47:43 UTC  CROP  P03 P03_c01.jpg scan_box=1150,268,1420,407 size=700x360
2026-12-03 11:47:43 UTC  CROP  P03 P03_c02.jpg scan_box=1396,171,1660,339 size=700x445 on=page.jpg
2026-12-03 11:47:43 UTC  CROP  P05 P05_c01.jpg scan_box=788,470,964,594 size=700x493
2026-12-03 11:47:43 UTC  CROP  P06 P06_c01.jpg scan_box=316,703,594,805 size=700x257
2026-12-03 11:47:44 UTC  CROP  P07 P07_c01.jpg scan_box=1298,666,1541,767 size=700x291
2026-12-03 11:47:44 UTC  CROP  P08 P08_c01.jpg scan_box=972,786,1101,866 size=700x434
2026-12-03 11:47:44 UTC  CROP  P09 P09_c01.jpg scan_box=466,876,573,973 size=700x635
2026-12-03 11:47:44 UTC  CROP  P10 P10_c01.jpg scan_box=446,1382,751,1500 size=700x271
2026-12-03 11:47:44 UTC  CROP  P11 P11_c01.jpg scan_box=1144,1325,1409,1418 size=700x246
2026-12-03 11:47:44 UTC  CROP  P12 P12_c01.jpg scan_box=799,1468,1050,1533 size=700x181
2026-12-03 11:47:45 UTC  CROP  P13 P13_c01.jpg scan_box=1260,1401,1637,1495 size=700x175
2026-12-03 11:47:45 UTC  CROP  P14 P14_c01.jpg scan_box=1103,1569,1588,1662 size=700x134
2026-12-03 11:47:45 UTC  CROP  P15 P15_c01.jpg scan_box=563,1764,765,1855 size=700x315
2026-12-03 11:47:45 UTC  CROP  P16 P16_c01.jpg scan_box=601,1827,852,1916 size=700x248
2026-12-03 11:47:45 UTC  CROP  P18 P18_c01.jpg scan_box=1083,1943,1357,2057 size=700x291
2026-12-03 11:47:45 UTC  CROP  P19 P19_c01.jpg scan_box=324,2111,641,2235 size=700x274 on=G04
2026-12-03 11:47:46 UTC  CROP  P20 P20_c01.jpg scan_box=20,1112,508,1552 size=700x631 on=G04
2026-12-03 11:47:46 UTC  CROP  P20 P20_c02.jpg scan_box=17,1474,415,1962 size=571x700 on=G04
2026-12-03 11:48:28 UTC  CROP  P14 P14_c02.jpg scan_box=1171,1501,1574,1586 size=700x148
2026-12-03 11:48:28 UTC  CROP  P16 P16_c02.jpg scan_box=1072,1777,1295,1858 size=700x254
2026-12-03 11:49:31 UTC  READINGS  places=18 letters=36 seen_sha256=f9791182c5fdecf368d42733b015a9250cc74dbd818d1d31e4988aac848f49c9
2026-12-03 11:51:18 UTC  CROP  P07 P07_c02.jpg scan_box=329,814,521,901 size=700x317 on=G03
2026-12-03 11:52:34 UTC  APPLY  places=18 changed=9 page_sha256=2b03dff360b0c018d7f8565ecd6014b6dc8ff66de26ea15b835ea68d9e842a74 answers_sha256=09ae96cca9e25c21d0c3fe155cbaac487654184bf9ea912f252b1fe2b167a959 unknown_commands=0
2026-12-03 11:52:34 UTC  DONE  all conditions hold
```
