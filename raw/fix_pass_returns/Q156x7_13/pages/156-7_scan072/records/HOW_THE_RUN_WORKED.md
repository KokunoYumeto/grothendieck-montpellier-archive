# How the run worked: Q156x7_13_156-7_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_13_156-7_072

Page: cote 156-7, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 12:00:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 26 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

26 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 13 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 9 |
| kept, without a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:55:19 UTC  PLACES  places=26 pictures=5 his=0 placed_by_map=26
2026-12-03 11:56:18 UTC  CROP  P01 P01_c01.jpg scan_box=733,130,958,191 size=700x190
2026-12-03 11:56:19 UTC  CROP  P02 P02_c01.jpg scan_box=1026,195,1500,276 size=700x120
2026-12-03 11:56:19 UTC  CROP  P03 P03_c01.jpg scan_box=870,701,1091,766 size=700x206
2026-12-03 11:56:19 UTC  CROP  P04 P04_c01.jpg scan_box=1172,678,1293,752 size=700x428
2026-12-03 11:56:19 UTC  CROP  P06 P06_c01.jpg scan_box=567,852,828,940 size=700x236
2026-12-03 11:56:19 UTC  CROP  P08 P08_c01.jpg scan_box=912,902,1287,995 size=700x174
2026-12-03 11:56:19 UTC  CROP  P10 P10_c01.jpg scan_box=606,1014,1048,1090 size=700x120
2026-12-03 11:56:19 UTC  CROP  P11 P11_c01.jpg scan_box=648,1086,900,1166 size=700x222
2026-12-03 11:56:19 UTC  CROP  P12 P12_c01.jpg scan_box=594,1207,1255,1311 size=700x110
2026-12-03 11:56:20 UTC  CROP  P13 P13_c01.jpg scan_box=289,1311,790,1438 size=700x177
2026-12-03 11:56:20 UTC  CROP  P17 P17_c01.jpg scan_box=757,1682,898,1777 size=700x472
2026-12-03 11:56:20 UTC  CROP  P18 P18_c01.jpg scan_box=903,1692,1039,1769 size=700x396
2026-12-03 11:56:20 UTC  CROP  P19 P19_c01.jpg scan_box=1312,1624,1513,1740 size=700x404
2026-12-03 11:56:20 UTC  CROP  P20 P20_c01.jpg scan_box=954,1746,1282,1827 size=700x173
2026-12-03 11:56:20 UTC  CROP  P22 P22_c01.jpg scan_box=959,1902,1102,1990 size=700x431
2026-12-03 11:56:20 UTC  CROP  P23 P23_c01.jpg scan_box=579,1998,916,2083 size=700x177
2026-12-03 11:56:21 UTC  CROP  P24 P24_c01.jpg scan_box=338,2103,445,2187 size=700x550
2026-12-03 11:56:21 UTC  CROP  P27 P27_c01.jpg scan_box=713,2205,1028,2285 size=700x178
2026-12-03 11:56:21 UTC  CROP  P29 P29_c01.jpg scan_box=641,2287,823,2342 size=700x212 on=G04
2026-12-03 11:56:21 UTC  CROP  P31 P31_c01.jpg scan_box=761,2286,935,2343 size=700x229 on=G04
2026-12-03 11:57:29 UTC  READINGS  places=26 letters=50 seen_sha256=f2086a80940a630adb1c264af131d44912c21261d560472f486acdbf859b0c2e
2026-12-03 11:58:40 UTC  CROP  X01 X01_c01.jpg scan_box=967,1756,1164,1823 size=700x238 on=G04
2026-12-03 11:58:40 UTC  CROP  P17 P17_c02.jpg scan_box=321,1689,646,1783 size=700x202
2026-12-03 11:58:40 UTC  CROP  P13 P13_c02.jpg scan_box=1220,1315,1545,1391 size=700x164
2026-12-03 11:58:41 UTC  CROP  P20 P20_c02.jpg scan_box=1156,1731,1481,1828 size=700x209
2026-12-03 11:58:41 UTC  CROP  P08 P08_c02.jpg scan_box=872,903,1281,986 size=700x142
2026-12-03 12:00:25 UTC  APPLY-STOPPED  out/extra.tsv, row 1: that stretch lies inside a place of out/places.tsv; decide it in its row there.
2026-12-03 12:00:37 UTC  APPLY  places=26 changed=13 page_sha256=fa8f18ad4731079ebae64efad837da10796918039932b69979f0aab51bef3442 answers_sha256=65a6b16712bf72c85ced7d1bfe5e31f3accab762bf2bed70c791ba747011aa68 unknown_commands=0
2026-12-03 12:00:37 UTC  DONE  all conditions hold
```
