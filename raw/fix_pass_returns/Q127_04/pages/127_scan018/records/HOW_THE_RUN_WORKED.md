# How the run worked: Q127_04_127_018

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q127_04_127_018

Page: cote 127, scan 18. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:46:30 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=20
2026-12-02 12:48:57 UTC  CROP  P01 P01_c01.jpg scan_box=763,128,973,255 size=700x423
2026-12-02 12:48:57 UTC  CROP  P02 P02_c01.jpg scan_box=1202,313,1597,434 size=700x214
2026-12-02 12:48:57 UTC  CROP  P03 P03_c01.jpg scan_box=758,453,1231,532 size=700x117
2026-12-02 12:48:58 UTC  CROP  P04 P04_c01.jpg scan_box=1492,468,1664,586 size=700x480 on=page.jpg
2026-12-02 12:48:58 UTC  CROP  P05 P05_c01.jpg scan_box=776,631,924,696 size=700x307
2026-12-02 12:48:58 UTC  CROP  P06 P06_c01.jpg scan_box=227,327,484,557 size=700x626
2026-12-02 12:48:58 UTC  CROP  P06 P06_c02.jpg scan_box=241,486,553,669 size=700x411
2026-12-02 12:48:58 UTC  CROP  P07 P07_c01.jpg scan_box=322,774,555,844 size=700x210 on=G02
2026-12-02 12:48:59 UTC  CROP  P09 P09_c01.jpg scan_box=277,877,439,993 size=700x501
2026-12-02 12:48:59 UTC  CROP  P10 P10_c01.jpg scan_box=759,984,944,1135 size=700x571
2026-12-02 12:48:59 UTC  CROP  P11 P11_c01.jpg scan_box=421,1114,896,1239 size=700x184
2026-12-02 12:48:59 UTC  CROP  P13 P13_c01.jpg scan_box=771,1248,1024,1343 size=700x263
2026-12-02 12:49:00 UTC  CROP  P15 P15_c01.jpg scan_box=719,1367,916,1443 size=700x270
2026-12-02 12:49:00 UTC  CROP  P16 P16_c01.jpg scan_box=1099,1341,1202,1435 size=700x639
2026-12-02 12:49:00 UTC  CROP  P17 P17_c01.jpg scan_box=640,1522,918,1634 size=700x282
2026-12-02 12:49:00 UTC  CROP  P17 P17_c02.jpg scan_box=1012,1514,1525,1660 size=700x199
2026-12-02 12:49:00 UTC  CROP  P18 P18_c01.jpg scan_box=296,1682,382,1753 size=700x578
2026-12-02 12:49:01 UTC  CROP  P19 P19_c01.jpg scan_box=335,1776,596,1915 size=700x373
2026-12-02 12:49:01 UTC  CROP  P19 P19_c02.jpg scan_box=584,1778,793,1879 size=700x338
2026-12-02 12:49:01 UTC  CROP  P19 P19_c03.jpg scan_box=1308,1741,1662,1863 size=700x241
2026-12-02 12:50:49 UTC  READINGS  places=17 letters=34 seen_sha256=2036b036a7ddda38ac4d9ff7625b4db1d5025be6d3f3f17a8192630271a1c7d1
2026-12-02 12:52:06 UTC  CROP  P19 P19_c04.jpg scan_box=1113,1779,1216,1847 size=700x462 on=G04
2026-12-02 12:52:06 UTC  CROP  X01 X01_c01.jpg scan_box=1211,1927,1404,2002 size=700x272 on=G04
2026-12-02 12:54:02 UTC  APPLY  places=17 changed=11 page_sha256=00f79265fb189aa07de35948c32346b1a499ac34cc88d98d33dcec4fc7a38472 answers_sha256=c447a8b531f36a8f279410947b5e919dc770b8817d40c2316099e92402d8d4ec unknown_commands=0
2026-12-02 12:54:03 UTC  DONE  all conditions hold
2026-12-02 13:24:42 UTC  APPLY  places=17 changed=11 page_sha256=00f79265fb189aa07de35948c32346b1a499ac34cc88d98d33dcec4fc7a38472 answers_sha256=f160efaa1e9ecb03287c4b20274d62196d4c9ce280f7133c532b3901358fe5a6 unknown_commands=0
2026-12-02 13:24:43 UTC  DONE  all conditions hold
2026-12-02 13:26:21 UTC  DONE  all conditions hold
```
