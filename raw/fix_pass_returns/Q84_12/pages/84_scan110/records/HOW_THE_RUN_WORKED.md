# How the run worked: Q84_12_84_110

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_12_84_110

Page: cote 84, scan 110. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 27 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| PLAIN | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 16 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:59 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=22
2026-12-02 11:41:01 UTC  CROP  P01 P01_c01.jpg scan_box=571,117,700,165 size=700x260
2026-12-02 11:41:02 UTC  CROP  P02 P02_c01.jpg scan_box=849,137,1009,206 size=700x302
2026-12-02 11:41:02 UTC  CROP  P03 P03_c01.jpg scan_box=363,322,478,381 size=700x359
2026-12-02 11:41:02 UTC  CROP  P04 P04_c01.jpg scan_box=730,320,976,388 size=700x193
2026-12-02 11:41:02 UTC  CROP  P05 P05_c01.jpg scan_box=363,370,599,469 size=700x294
2026-12-02 11:41:02 UTC  CROP  P07 P07_c01.jpg scan_box=412,548,663,638 size=700x251
2026-12-02 11:41:03 UTC  CROP  P07 P07_c02.jpg scan_box=892,565,1365,625 size=700x89
2026-12-02 11:41:03 UTC  CROP  P08 P08_c01.jpg scan_box=520,679,623,735 size=700x381
2026-12-02 11:41:03 UTC  CROP  P08 P08_c02.jpg scan_box=782,730,950,800 size=700x292
2026-12-02 11:41:03 UTC  CROP  P09 P09_c01.jpg scan_box=1253,810,1495,881 size=700x205
2026-12-02 11:41:03 UTC  CROP  P11 P11_c01.jpg scan_box=354,1005,592,1114 size=700x321
2026-12-02 11:41:04 UTC  CROP  P12 P12_c01.jpg scan_box=353,1175,698,1272 size=700x197
2026-12-02 11:41:04 UTC  CROP  P14 P14_c01.jpg scan_box=532,1315,730,1443 size=700x453 on=G04
2026-12-02 11:41:04 UTC  CROP  P17 P17_c01.jpg scan_box=604,1499,776,1591 size=700x374
2026-12-02 11:41:04 UTC  CROP  P17 P17_c02.jpg scan_box=1016,1580,1270,1669 size=700x245
2026-12-02 11:41:04 UTC  CROP  P18 P18_c01.jpg scan_box=655,1771,1010,1894 size=700x243 on=G05
2026-12-02 11:41:05 UTC  CROP  P19 P19_c01.jpg scan_box=1295,1823,1347,1872 size=700x660
2026-12-02 11:41:05 UTC  CROP  P20 P20_c01.jpg scan_box=1425,1817,1492,1873 size=700x585
2026-12-02 11:41:05 UTC  CROP  P21 P21_c01.jpg scan_box=835,2009,1402,2092 size=700x102
2026-12-02 11:41:05 UTC  CROP  P22 P22_c01.jpg scan_box=518,2091,671,2193 size=700x467
2026-12-02 11:41:05 UTC  CROP  P23 P23_c01.jpg scan_box=615,2123,951,2231 size=700x225
2026-12-02 11:41:05 UTC  CROP  P24 P24_c01.jpg scan_box=1158,134,1663,250 size=700x161 on=G01
2026-12-02 11:41:06 UTC  CROP  P26 P26_c01.jpg scan_box=695,997,1153,1094 size=700x148 on=G03
2026-12-02 11:41:06 UTC  CROP  P26 P26_c02.jpg scan_box=746,1074,1597,1149 size=700x62 on=G03
2026-12-02 11:42:08 UTC  CROP  P24 P24_c02.jpg scan_box=1306,242,1545,328 size=700x252 on=G01
2026-12-02 11:42:08 UTC  CROP  X01 X01_c01.jpg scan_box=424,496,912,576 size=700x115 on=G02
2026-12-02 11:42:46 UTC  CROP  X02 X02_c01.jpg scan_box=1189,429,1574,519 size=700x164 on=G01
2026-12-02 11:43:39 UTC  READINGS  places=20 letters=40 seen_sha256=bcc1d6bd109c06aa06d42b4130940aa32d125df7e82734a175d8975439060802
2026-12-02 11:47:02 UTC  APPLY  places=20 changed=6 page_sha256=8499c202dddc79417e74876b3d67b9b307699da7bb8a7b39440618a92d86dd0a answers_sha256=6f75940eba94f8bd779730f8d90dc864adc6f6462b25e45b867a3b7d5cab8790 unknown_commands=0
2026-12-02 11:47:02 UTC  DONE  all conditions hold
2026-12-02 12:18:44 UTC  DONE  all conditions hold
```
