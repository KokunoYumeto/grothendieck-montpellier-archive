# How the run worked: P78_02_78_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P78_02_78_007

Page: cote 78, scan 7. Written by tools/done.py from out/progress.log, 2026-12-01 18:35:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 18:31:58 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=27
2026-12-01 18:32:45 UTC  CROP  P01 P01_c01.jpg scan_box=192,46,362,142 size=700x395
2026-12-01 18:32:46 UTC  CROP  P04 P04_c01.jpg scan_box=1262,400,1413,475 size=700x348
2026-12-01 18:32:47 UTC  CROP  P05 P05_c01.jpg scan_box=232,488,382,584 size=700x448
2026-12-01 18:32:47 UTC  CROP  P06 P06_c01.jpg scan_box=1117,487,1354,563 size=700x224
2026-12-01 18:32:48 UTC  CROP  P07 P07_c01.jpg scan_box=265,550,452,654 size=700x389
2026-12-01 18:32:48 UTC  CROP  P08 P08_c01.jpg scan_box=636,643,790,746 size=700x468
2026-12-01 18:32:49 UTC  CROP  P08 P08_c02.jpg scan_box=917,636,1025,765 size=586x700
2026-12-01 18:32:49 UTC  CROP  P08 P08_c03.jpg scan_box=1403,659,1626,750 size=700x286
2026-12-01 18:32:50 UTC  CROP  P09 P09_c01.jpg scan_box=658,814,853,922 size=700x388
2026-12-01 18:32:50 UTC  CROP  P11 P11_c01.jpg scan_box=291,1015,1012,1090 size=700x73
2026-12-01 18:32:50 UTC  CROP  P12 P12_c01.jpg scan_box=812,1070,1223,1168 size=700x167
2026-12-01 18:32:51 UTC  CROP  P13 P13_c01.jpg scan_box=721,1157,859,1229 size=700x365
2026-12-01 18:32:51 UTC  CROP  P13 P13_c02.jpg scan_box=298,1245,408,1310 size=700x414
2026-12-01 18:32:52 UTC  CROP  P14 P14_c01.jpg scan_box=722,1453,940,1570 size=700x376
2026-12-01 18:32:52 UTC  CROP  P15 P15_c01.jpg scan_box=474,1648,681,1712 size=700x216
2026-12-01 18:32:52 UTC  CROP  P17 P17_c01.jpg scan_box=780,1739,928,1819 size=700x378
2026-12-01 18:32:53 UTC  CROP  P18 P18_c01.jpg scan_box=469,1980,541,2093 size=446x700
2026-12-01 18:32:53 UTC  CROP  P19 P19_c01.jpg scan_box=652,1982,735,2060 size=700x658
2026-12-01 18:32:54 UTC  CROP  P23 P23_c01.jpg scan_box=822,2079,961,2183 size=700x524
2026-12-01 18:32:55 UTC  CROP  P25 P25_c01.jpg scan_box=790,2183,974,2302 size=700x453
2026-12-01 18:32:55 UTC  CROP  P26 P26_c01.jpg scan_box=1270,2183,1621,2255 size=700x144
2026-12-01 18:33:24 UTC  CROP  P07 P07_c02.jpg scan_box=1524,490,1585,587 size=440x700
2026-12-01 18:33:25 UTC  CROP  P11 P11_c02.jpg scan_box=416,1022,478,1075 size=700x598
2026-12-01 18:33:25 UTC  CROP  P23 P23_c02.jpg scan_box=1042,2081,1139,2180 size=686x700
2026-12-01 18:34:06 UTC  READINGS  places=19 letters=36 seen_sha256=7b7fad2a295811042cb7f6bf9035448f1729a26667faddb746970f2e540b56bc
2026-12-01 18:35:51 UTC  APPLY  places=19 changed=8 page_sha256=4783f3edc6f5f6f0340d4dad97c3a8598f6f026001cb87bac656c57cc2f7314a answers_sha256=61c8ca867dd6d43712fd96506b2d0ae835da1723cb2cef01bdb97cd481d356ae unknown_commands=0
2026-12-01 18:35:52 UTC  DONE  all conditions hold
```
