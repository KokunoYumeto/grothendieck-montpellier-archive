# How the run worked: Q57_07_57_058

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_07_57_058

Page: cote 57, scan 58. Written by tools/done.py from out/progress.log, 2026-12-03 14:59:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 14 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:39:28 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=33
2026-12-03 14:41:38 UTC  CROP  P02 P02_c01.jpg scan_box=661,61,1362,185 size=700x124
2026-12-03 14:41:38 UTC  CROP  P05 P05_c01.jpg scan_box=1330,221,1445,296 size=700x457
2026-12-03 14:41:39 UTC  CROP  P06 P06_c01.jpg scan_box=679,305,1070,408 size=700x184
2026-12-03 14:41:39 UTC  CROP  P07 P07_c01.jpg scan_box=1442,257,1666,357 size=700x312 on=G01
2026-12-03 14:41:39 UTC  CROP  P08 P08_c01.jpg scan_box=1472,423,1578,518 size=700x627
2026-12-03 14:41:39 UTC  CROP  P09 P09_c01.jpg scan_box=1004,502,1144,613 size=700x555
2026-12-03 14:41:39 UTC  CROP  P10 P10_c01.jpg scan_box=1300,706,1374,796 size=576x700
2026-12-03 14:41:39 UTC  CROP  P11 P11_c01.jpg scan_box=1179,811,1260,903 size=616x700
2026-12-03 14:41:39 UTC  CROP  P13 P13_c01.jpg scan_box=1066,886,1130,950 size=700x700
2026-12-03 14:41:40 UTC  CROP  P15 P15_c01.jpg scan_box=1294,910,1354,969 size=700x688
2026-12-03 14:41:40 UTC  CROP  P17 P17_c01.jpg scan_box=794,1023,1094,1105 size=700x191
2026-12-03 14:41:40 UTC  CROP  P19 P19_c01.jpg scan_box=1316,1114,1500,1197 size=700x316
2026-12-03 14:41:40 UTC  CROP  P24 P24_c01.jpg scan_box=654,1524,834,1591 size=700x261
2026-12-03 14:41:40 UTC  CROP  P25 P25_c01.jpg scan_box=775,1604,937,1669 size=700x281
2026-12-03 14:41:40 UTC  CROP  P26 P26_c01.jpg scan_box=567,1692,729,1758 size=700x285
2026-12-03 14:41:41 UTC  CROP  P27 P27_c01.jpg scan_box=930,1692,1123,1753 size=700x221
2026-12-03 14:41:41 UTC  CROP  P28 P28_c01.jpg scan_box=1156,1658,1344,1749 size=700x339
2026-12-03 14:41:41 UTC  CROP  P29 P29_c01.jpg scan_box=542,1737,766,1842 size=700x328
2026-12-03 14:41:41 UTC  CROP  P30 P30_c01.jpg scan_box=764,1728,1048,1825 size=700x239
2026-12-03 14:41:41 UTC  CROP  P33 P33_c01.jpg scan_box=1063,1994,1635,2101 size=700x131
2026-12-03 14:41:41 UTC  CROP  P35 P35_c01.jpg scan_box=11,391,305,875 size=425x700 on=page.jpg
2026-12-03 14:41:42 UTC  CROP  P37 P37_c01.jpg scan_box=15,517,255,871 size=475x700 on=page.jpg
2026-12-03 14:41:42 UTC  CROP  X01 X01_c01.jpg scan_box=453,1711,538,1763 size=700x428 on=G04
2026-12-03 14:51:22 UTC  READINGS  places=22 letters=42 seen_sha256=e906df98e700232c29ac270cc72fe4b9bff49fc3f087636e0e563cb5094864f8
2026-12-03 14:54:42 UTC  CROP  P08 P08_c02.jpg scan_box=1297,403,1461,504 size=700x431 on=G02
2026-12-03 14:57:37 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 14:58:10 UTC  APPLY  places=22 changed=11 page_sha256=b219474083c272bbb664097f8e74ff4982e6bda2b736d285c2db3c032d55cfbe answers_sha256=77238fad25bd2253f3dd3fbc5fe4e2a5aa53dc9c091eafd3722956efed1c035c unknown_commands=0
2026-12-03 14:58:10 UTC  DONE  all conditions hold
2026-12-03 14:59:25 UTC  DONE  all conditions hold
```
