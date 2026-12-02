# How the run worked: Q18_01_18_040

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_01_18_040

Page: cote 18, scan 40. Written by tools/done.py from out/progress.log, 2026-12-02 09:39:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 1 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 18 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 14 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:22 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=26
2026-12-02 09:16:24 UTC  CROP  P01 P01_c01.jpg scan_box=1398,179,1669,316 size=700x354 on=page.jpg
2026-12-02 09:16:24 UTC  CROP  P02 P02_c01.jpg scan_box=872,159,960,229 size=700x557
2026-12-02 09:16:24 UTC  CROP  P03 P03_c01.jpg scan_box=1071,164,1261,239 size=700x276
2026-12-02 09:16:24 UTC  CROP  P06 P06_c01.jpg scan_box=722,344,957,418 size=700x220
2026-12-02 09:16:25 UTC  CROP  P07 P07_c01.jpg scan_box=445,418,700,490 size=700x198
2026-12-02 09:16:25 UTC  CROP  P08 P08_c01.jpg scan_box=449,462,703,540 size=700x215
2026-12-02 09:16:25 UTC  CROP  P11 P11_c01.jpg scan_box=818,550,950,625 size=700x398
2026-12-02 09:16:25 UTC  CROP  P12 P12_c01.jpg scan_box=1118,540,1223,605 size=700x433
2026-12-02 09:16:25 UTC  CROP  P13 P13_c01.jpg scan_box=563,585,1265,676 size=700x91
2026-12-02 09:16:26 UTC  CROP  P14 P14_c01.jpg scan_box=471,664,943,778 size=700x169
2026-12-02 09:16:26 UTC  CROP  P14 P14_c02.jpg scan_box=1130,653,1656,759 size=700x141
2026-12-02 09:16:26 UTC  CROP  P16 P16_c01.jpg scan_box=735,859,1229,947 size=700x125
2026-12-02 09:16:26 UTC  CROP  P17 P17_c01.jpg scan_box=569,1058,657,1165 size=576x700
2026-12-02 09:16:26 UTC  CROP  P17 P17_c02.jpg scan_box=680,1039,1090,1154 size=700x196
2026-12-02 09:16:26 UTC  CROP  P18 P18_c01.jpg scan_box=274,1441,462,1516 size=700x279 on=G04
2026-12-02 09:16:26 UTC  CROP  P19 P19_c01.jpg scan_box=766,1406,1081,1488 size=700x182
2026-12-02 09:16:27 UTC  CROP  P22 P22_c01.jpg scan_box=564,1707,661,1782 size=700x541
2026-12-02 09:16:27 UTC  CROP  P23 P23_c01.jpg scan_box=935,1696,1124,1753 size=700x211
2026-12-02 09:16:27 UTC  CROP  P23 P23_c02.jpg scan_box=1213,1685,1467,1756 size=700x196
2026-12-02 09:16:27 UTC  CROP  P23 P23_c03.jpg scan_box=1505,1676,1665,1743 size=700x293
2026-12-02 09:16:27 UTC  CROP  P25 P25_c01.jpg scan_box=904,1910,1357,2002 size=700x142
2026-12-02 09:16:27 UTC  CROP  P26 P26_c01.jpg scan_box=763,2024,1095,2089 size=700x137
2026-12-02 09:16:28 UTC  CROP  P27 P27_c01.jpg scan_box=26,1162,331,1712 size=388x700 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P27 P27_c02.jpg scan_box=22,655,324,1182 size=401x700 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P27 P27_c03.jpg scan_box=22,202,339,682 size=462x700 on=page.jpg
2026-12-02 09:16:28 UTC  CROP  P27 P27_c04.jpg scan_box=26,15,335,229 size=700x485 on=page.jpg
2026-12-02 09:17:06 UTC  CROP  P01 P01_c02.jpg scan_box=1398,61,1665,175 size=700x299 on=page.jpg
2026-12-02 09:17:06 UTC  CROP  P01 P01_c03.jpg scan_box=264,152,360,241 size=700x649
2026-12-02 09:18:14 UTC  READINGS  places=25 letters=49 seen_sha256=13ec2668a72c77a60da0208d24155f20512f5292e05d4922b8e48eb52a727627
2026-12-02 09:19:39 UTC  CROP  P27 P27_c05.jpg scan_box=152,125,210,225 size=406x700 on=page.jpg
2026-12-02 09:20:57 UTC  APPLY  places=25 changed=5 page_sha256=f0f5fd2170a0c70951939a05d0d263ca60c8a00ddff2fd9468735a7885f87013 answers_sha256=9a571d2c99ac8319310f8fa011c8d6a0729144b649d7219a760e23ed90dabd5b unknown_commands=0
2026-12-02 09:20:57 UTC  DONE  all conditions hold
2026-12-02 09:39:21 UTC  DONE  all conditions hold
```
