# How the run worked: Q57_26_57_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_26_57_145

Page: cote 57, scan 145. Written by tools/done.py from out/progress.log, 2026-12-03 16:01:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:14 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=22
2026-12-03 15:36:36 UTC  CROP  P03 P03_c01.jpg scan_box=729,347,1213,447 size=700x145
2026-12-03 15:36:36 UTC  CROP  P04 P04_c01.jpg scan_box=937,448,1008,545 size=512x700
2026-12-03 15:36:37 UTC  CROP  P06 P06_c01.jpg scan_box=408,671,849,756 size=700x135
2026-12-03 15:36:38 UTC  CROP  P06 P06_c02.jpg scan_box=848,647,1423,741 size=700x114
2026-12-03 15:36:38 UTC  CROP  P07 P07_c01.jpg scan_box=609,771,682,848 size=664x700
2026-12-03 15:36:39 UTC  CROP  P09 P09_c01.jpg scan_box=252,932,644,1018 size=700x154
2026-12-03 15:36:39 UTC  CROP  P10 P10_c01.jpg scan_box=557,963,870,1086 size=700x275
2026-12-03 15:36:40 UTC  CROP  P11 P11_c01.jpg scan_box=1153,1076,1335,1155 size=700x304
2026-12-03 15:36:40 UTC  CROP  P12 P12_c01.jpg scan_box=17,1240,292,1328 size=700x224
2026-12-03 15:36:41 UTC  CROP  P12 P12_c02.jpg scan_box=284,1221,702,1323 size=700x171
2026-12-03 15:36:42 UTC  CROP  P12 P12_c03.jpg scan_box=926,1180,1591,1277 size=700x102
2026-12-03 15:36:43 UTC  CROP  P13 P13_c01.jpg scan_box=1046,1292,1212,1379 size=700x367
2026-12-03 15:36:43 UTC  CROP  P14 P14_c01.jpg scan_box=276,1509,514,1590 size=700x238
2026-12-03 15:36:44 UTC  CROP  P14 P14_c02.jpg scan_box=765,1505,892,1583 size=700x430
2026-12-03 15:36:44 UTC  CROP  P16 P16_c01.jpg scan_box=1189,1577,1400,1647 size=700x232
2026-12-03 15:36:45 UTC  CROP  P17 P17_c01.jpg scan_box=278,1751,487,1832 size=700x271
2026-12-03 15:36:45 UTC  CROP  P17 P17_c02.jpg scan_box=545,1697,899,1802 size=700x208
2026-12-03 15:36:46 UTC  CROP  P18 P18_c01.jpg scan_box=1010,1765,1338,1853 size=700x188
2026-12-03 15:36:47 UTC  CROP  P19 P19_c01.jpg scan_box=1113,1819,1501,1894 size=700x135
2026-12-03 15:36:48 UTC  CROP  P20 P20_c01.jpg scan_box=665,1898,1207,1988 size=700x116
2026-12-03 15:38:17 UTC  CROP  P12 P12_c04.jpg scan_box=17,1248,147,1327 size=700x425
2026-12-03 15:39:15 UTC  READINGS  places=15 letters=29 seen_sha256=192cdf922efe83c90902e169963ec784d165b20a833fc7b1dbdc30dcbaf277c7
2026-12-03 15:44:26 UTC  APPLY  places=15 changed=7 page_sha256=cc4e607d29cfc36ae76eb011709cb9558dc3b99eb9c3251b7a55369941498d4b answers_sha256=aa0babd9f86e0667075833a5093067751779af3aa245e5f4d5422f73890f882a unknown_commands=0
2026-12-03 15:44:26 UTC  DONE  all conditions hold
2026-12-03 16:01:00 UTC  DONE  all conditions hold
```
