# How the run worked: Q156x9_24_156-9_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x9_24_156-9_120

Page: cote 156-9, scan 120. Written by tools/done.py from out/progress.log, 2026-12-03 14:58:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:52:36 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=21
2026-12-03 14:53:48 UTC  CROP  P01 P01_c01.jpg scan_box=617,127,1127,210 size=700x114
2026-12-03 14:53:48 UTC  CROP  P02 P02_c01.jpg scan_box=848,171,996,268 size=700x459
2026-12-03 14:53:48 UTC  CROP  P03 P03_c01.jpg scan_box=725,274,880,369 size=700x429
2026-12-03 14:53:49 UTC  CROP  P04 P04_c01.jpg scan_box=572,640,921,781 size=700x283
2026-12-03 14:53:49 UTC  CROP  P05 P05_c01.jpg scan_box=1512,622,1585,725 size=496x700
2026-12-03 14:53:49 UTC  CROP  P06 P06_c01.jpg scan_box=675,778,755,874 size=583x700
2026-12-03 14:53:49 UTC  CROP  P06 P06_c02.jpg scan_box=1062,763,1262,848 size=700x298
2026-12-03 14:53:50 UTC  CROP  P08 P08_c01.jpg scan_box=607,1009,884,1098 size=700x225
2026-12-03 14:53:50 UTC  CROP  P09 P09_c01.jpg scan_box=309,1127,575,1249 size=700x321
2026-12-03 14:53:50 UTC  CROP  P10 P10_c01.jpg scan_box=1060,1071,1255,1230 size=700x571
2026-12-03 14:53:50 UTC  CROP  P11 P11_c01.jpg scan_box=560,1325,1050,1453 size=700x183
2026-12-03 14:53:50 UTC  CROP  P12 P12_c01.jpg scan_box=1241,1299,1455,1392 size=700x304
2026-12-03 14:53:51 UTC  CROP  P13 P13_c01.jpg scan_box=853,1435,949,1512 size=700x561
2026-12-03 14:53:51 UTC  CROP  P14 P14_c01.jpg scan_box=306,1573,589,1667 size=700x233
2026-12-03 14:53:51 UTC  CROP  P16 P16_c01.jpg scan_box=315,1848,1020,2010 size=700x161
2026-12-03 14:53:51 UTC  CROP  P18 P18_c01.jpg scan_box=1185,2003,1390,2104 size=700x345
2026-12-03 14:53:51 UTC  CROP  P19 P19_c01.jpg scan_box=309,2136,615,2215 size=700x181
2026-12-03 14:53:52 UTC  CROP  P21 P21_c01.jpg scan_box=1456,2241,1660,2326 size=700x292
2026-12-03 14:55:28 UTC  READINGS  places=17 letters=28 seen_sha256=dfadd2ca368812f2f5cf0c9b89aba71f1ad6237cb753574186530bf694f5055c
2026-12-03 14:56:12 UTC  CROP  P10 P10_c02.jpg scan_box=1240,1084,1641,1184 size=700x175
2026-12-03 14:56:12 UTC  CROP  P06 P06_c03.jpg scan_box=777,1664,867,1742 size=700x607 on=G03
2026-12-03 14:58:46 UTC  APPLY  places=17 changed=13 page_sha256=4143e360b464894e2ea306a0ec01df16e0eec5a5dab12f44bd08f51b31b0c465 answers_sha256=f8c65d2a3566e1913c5e17cc19eda104963e320a2bf3dc8d71e83192810f62a4 unknown_commands=0
2026-12-03 14:58:47 UTC  DONE  all conditions hold
```
