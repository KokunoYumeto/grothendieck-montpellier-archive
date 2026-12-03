# How the run worked: Q46_11_46_015

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_11_46_015

Page: cote 46, scan 15. Written by tools/done.py from out/progress.log, 2026-12-03 15:18:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:10:16 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=24
2026-12-03 15:11:37 UTC  CROP  P01 P01_c01.jpg scan_box=837,102,1398,212 size=700x137
2026-12-03 15:11:37 UTC  CROP  P02 P02_c01.jpg scan_box=1150,195,1289,302 size=700x539
2026-12-03 15:11:37 UTC  CROP  P03 P03_c01.jpg scan_box=1166,297,1520,383 size=700x170
2026-12-03 15:11:38 UTC  CROP  P04 P04_c01.jpg scan_box=423,439,523,545 size=660x700
2026-12-03 15:11:38 UTC  CROP  P05 P05_c01.jpg scan_box=533,454,880,540 size=700x173
2026-12-03 15:11:38 UTC  CROP  P06 P06_c01.jpg scan_box=1086,433,1300,553 size=700x393
2026-12-03 15:11:38 UTC  CROP  P07 P07_c01.jpg scan_box=343,559,611,684 size=700x326
2026-12-03 15:11:39 UTC  CROP  P08 P08_c01.jpg scan_box=685,533,1132,684 size=700x236
2026-12-03 15:11:39 UTC  CROP  P08 P08_c02.jpg scan_box=1163,557,1621,688 size=700x200
2026-12-03 15:11:39 UTC  CROP  P09 P09_c01.jpg scan_box=481,713,556,803 size=583x700
2026-12-03 15:11:39 UTC  CROP  P10 P10_c01.jpg scan_box=354,822,787,904 size=700x133
2026-12-03 15:11:40 UTC  CROP  P12 P12_c01.jpg scan_box=322,1130,1514,1250 size=700x70
2026-12-03 15:11:40 UTC  CROP  P14 P14_c01.jpg scan_box=578,1393,970,1483 size=700x161
2026-12-03 15:11:40 UTC  CROP  P14 P14_c02.jpg scan_box=984,1388,1344,1503 size=700x224
2026-12-03 15:11:40 UTC  CROP  P15 P15_c01.jpg scan_box=1041,1523,1177,1579 size=700x288
2026-12-03 15:11:41 UTC  CROP  P18 P18_c01.jpg scan_box=1497,1582,1667,1685 size=700x424
2026-12-03 15:11:41 UTC  CROP  P19 P19_c01.jpg scan_box=1380,1722,1561,1804 size=700x317
2026-12-03 15:11:41 UTC  CROP  P20 P20_c01.jpg scan_box=924,1832,1178,1925 size=700x256
2026-12-03 15:11:42 UTC  CROP  P21 P21_c01.jpg scan_box=712,1921,829,1980 size=700x353
2026-12-03 15:11:42 UTC  CROP  P22 P22_c01.jpg scan_box=1221,1870,1664,1983 size=700x179
2026-12-03 15:11:42 UTC  CROP  P25 P25_c01.jpg scan_box=7,512,430,1071 size=530x700
2026-12-03 15:11:42 UTC  CROP  P25 P25_c02.jpg scan_box=7,11,433,558 size=545x700
2026-12-03 15:13:27 UTC  READINGS  places=19 letters=36 seen_sha256=fb4a5e22008dda7f3417d078793daa0bb1241de77690441b2ac5a2c3a8ec0a5d
2026-12-03 15:15:40 UTC  CROP  X01 X01_c01.jpg scan_box=363,438,714,546 size=700x215 on=G01
2026-12-03 15:15:40 UTC  CROP  P25 P25_c03.jpg scan_box=19,303,106,619 size=193x700
2026-12-03 15:18:13 UTC  APPLY  places=19 changed=10 page_sha256=5fe453ca83fed9facd53181a6dfc86ecdd6ffa2fd5ac2e099286a3135b66d258 answers_sha256=af6583c1e7c16d9f5c4e50478f34ed821ce752918193146fdfb66eeeffe70157 unknown_commands=0
2026-12-03 15:18:13 UTC  DONE  all conditions hold
```
