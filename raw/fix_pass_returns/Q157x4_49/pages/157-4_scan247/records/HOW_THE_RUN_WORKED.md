# How the run worked: Q157x4_49_157-4_247

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_49_157-4_247

Page: cote 157-4, scan 247. Written by tools/done.py from out/progress.log, 2026-12-03 15:55:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 9 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:32:12 UTC  PLACES  places=15 pictures=3 his=0 placed_by_map=31
2026-12-03 15:33:40 UTC  CROP  P01 P01_c01.jpg scan_box=759,222,1374,389 size=700x190
2026-12-03 15:33:41 UTC  CROP  P03 P03_c01.jpg scan_box=397,525,521,605 size=700x452
2026-12-03 15:33:41 UTC  CROP  P09 P09_c01.jpg scan_box=258,1038,425,1120 size=700x344
2026-12-03 15:33:41 UTC  CROP  P11 P11_c01.jpg scan_box=831,931,1188,1029 size=700x192
2026-12-03 15:33:41 UTC  CROP  P13 P13_c01.jpg scan_box=1124,1061,1362,1155 size=700x276
2026-12-03 15:33:42 UTC  CROP  P14 P14_c01.jpg scan_box=1012,1140,1523,1267 size=700x174
2026-12-03 15:33:42 UTC  CROP  P15 P15_c01.jpg scan_box=1310,1222,1485,1303 size=700x324
2026-12-03 15:33:42 UTC  CROP  P20 P20_c01.jpg scan_box=705,1703,978,1830 size=700x326
2026-12-03 15:33:43 UTC  CROP  P22 P22_c01.jpg scan_box=648,1831,800,1907 size=700x350
2026-12-03 15:33:43 UTC  CROP  P23 P23_c01.jpg scan_box=1285,1719,1614,1805 size=700x183
2026-12-03 15:33:43 UTC  CROP  P25 P25_c01.jpg scan_box=814,1898,965,1955 size=700x264
2026-12-03 15:33:44 UTC  CROP  P26 P26_c01.jpg scan_box=1473,1808,1627,1878 size=700x318
2026-12-03 15:33:44 UTC  CROP  P28 P28_c01.jpg scan_box=954,1944,1125,2032 size=700x360
2026-12-03 15:33:44 UTC  CROP  P28 P28_c02.jpg scan_box=1111,1854,1644,1956 size=700x134
2026-12-03 15:33:44 UTC  CROP  P29 P29_c01.jpg scan_box=756,2117,1022,2221 size=700x274
2026-12-03 15:33:45 UTC  CROP  P30 P30_c01.jpg scan_box=1054,2107,1157,2174 size=700x455
2026-12-03 15:35:31 UTC  CROP  P14 P14_c02.jpg scan_box=1297,1111,1525,1250 size=700x427
2026-12-03 15:36:07 UTC  READINGS  places=15 letters=15 seen_sha256=6faa617c8f23dad5822a1e6d9612468058172a78f8e9154222a8b6b418af481b
2026-12-03 15:39:03 UTC  CROP  X01 X01_c01.jpg scan_box=716,1239,821,1300 size=700x407 on=G02
2026-12-03 15:39:03 UTC  CROP  X02 X02_c01.jpg scan_box=406,1624,495,1677 size=700x417 on=G03
2026-12-03 15:39:03 UTC  CROP  X03 X03_c01.jpg scan_box=506,1916,745,2008 size=700x269 on=G03
2026-12-03 15:39:04 UTC  CROP  X04 X04_c01.jpg scan_box=1359,2073,1590,2156 size=700x252 on=G03
2026-12-03 15:40:43 UTC  APPLY  places=15 changed=15 page_sha256=6832246fce2816c6e57ae755452ca76ab0fcfd891f3875a3f808b75f60fde0a2 answers_sha256=5f9e3473ad6908eead6b9afcb19b5c3adbd53e12ae005377318dc7d763e3632e unknown_commands=0
2026-12-03 15:40:43 UTC  DONE  all conditions hold
2026-12-03 15:55:30 UTC  DONE  all conditions hold
```
