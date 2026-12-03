# How the run worked: Q157x5a_21_157-5_634

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_21_157-5_634

Page: cote 157-5, scan 634. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:50 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:48:26 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=26
2026-12-03 15:49:47 UTC  CROP  P03 P03_c01.jpg scan_box=1252,168,1420,278 size=700x458
2026-12-03 15:49:47 UTC  CROP  P04 P04_c01.jpg scan_box=831,263,1092,389 size=700x338
2026-12-03 15:49:48 UTC  CROP  P05 P05_c01.jpg scan_box=1210,382,1471,478 size=700x257
2026-12-03 15:49:48 UTC  CROP  P09 P09_c01.jpg scan_box=249,898,573,1027 size=700x279
2026-12-03 15:49:48 UTC  CROP  P12 P12_c01.jpg scan_box=488,1046,802,1199 size=700x341
2026-12-03 15:49:49 UTC  CROP  P14 P14_c01.jpg scan_box=1228,1040,1383,1154 size=700x515
2026-12-03 15:49:49 UTC  CROP  P18 P18_c01.jpg scan_box=1500,1266,1648,1362 size=700x454
2026-12-03 15:49:49 UTC  CROP  P20 P20_c01.jpg scan_box=629,1511,1075,1635 size=700x195
2026-12-03 15:49:50 UTC  CROP  P20 P20_c02.jpg scan_box=278,1804,969,2051 size=700x250
2026-12-03 15:49:50 UTC  CROP  P21 P21_c01.jpg scan_box=1476,1961,1664,2076 size=700x428
2026-12-03 15:49:50 UTC  CROP  P21 P21_c02.jpg scan_box=273,2138,367,2231 size=700x693
2026-12-03 15:49:51 UTC  CROP  P25 P25_c01.jpg scan_box=617,2158,863,2265 size=700x304
2026-12-03 15:51:25 UTC  READINGS  places=10 letters=10 seen_sha256=836dd50744279d1d47cfa4374f31c81abeea349edf3aff4e1e9ff03b9e91a444
2026-12-03 15:53:49 UTC  CROP  X01 X01_c01.jpg scan_box=1462,1023,1666,1157 size=700x460 on=G02
2026-12-03 15:56:50 UTC  APPLY  places=10 changed=6 page_sha256=c4b422cfc06ed7b24e17ed39b63deedab17eb693898fec1ca91a413ea53d3d87 answers_sha256=f697b978f6a166c0423fd2aa687043bdc57211d21f7ae6817a00e18a38074781 unknown_commands=0
2026-12-03 15:56:50 UTC  DONE  all conditions hold
```
