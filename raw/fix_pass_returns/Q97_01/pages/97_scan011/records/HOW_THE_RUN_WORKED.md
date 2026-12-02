# How the run worked: Q97_01_97_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q97_01_97_011

Page: cote 97, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:23:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:07:28 UTC  PLACES  places=16 pictures=4 his=4 placed_by_map=24
2026-12-02 09:08:33 UTC  CROP  P01 P01_c01.jpg scan_box=347,207,539,289 size=700x299
2026-12-02 09:08:33 UTC  CROP  P02 P02_c01.jpg scan_box=1082,172,1646,282 size=700x137
2026-12-02 09:08:34 UTC  CROP  P02 P02_c02.jpg scan_box=555,314,780,422 size=700x336
2026-12-02 09:08:34 UTC  CROP  P02 P02_c03.jpg scan_box=536,431,877,522 size=700x187
2026-12-02 09:08:34 UTC  CROP  P02 P02_c04.jpg scan_box=870,322,1349,415 size=700x136
2026-12-02 09:08:34 UTC  CROP  P03 P03_c01.jpg scan_box=947,473,1209,564 size=700x243
2026-12-02 09:08:34 UTC  CROP  P04 P04_c01.jpg scan_box=943,568,1368,697 size=700x212
2026-12-02 09:08:34 UTC  CROP  P06 P06_c01.jpg scan_box=245,860,499,938 size=700x215 on=G02
2026-12-02 09:08:34 UTC  CROP  P07 P07_c01.jpg scan_box=798,894,907,964 size=700x450
2026-12-02 09:08:35 UTC  CROP  P07 P07_c02.jpg scan_box=1016,868,1397,1083 size=700x395
2026-12-02 09:08:35 UTC  CROP  P09 P09_c01.jpg scan_box=1340,1132,1641,1219 size=700x202
2026-12-02 09:08:35 UTC  CROP  P10 P10_c01.jpg scan_box=970,1283,1052,1355 size=700x615
2026-12-02 09:08:35 UTC  CROP  P13 P13_c01.jpg scan_box=944,1483,1423,1618 size=700x197
2026-12-02 09:08:35 UTC  CROP  P14 P14_c01.jpg scan_box=905,1657,1080,1716 size=700x236
2026-12-02 09:08:35 UTC  CROP  P16 P16_c01.jpg scan_box=1367,1695,1572,1756 size=700x208
2026-12-02 09:08:36 UTC  CROP  P17 P17_c01.jpg scan_box=388,1853,795,2029 size=700x303
2026-12-02 09:08:36 UTC  CROP  P18 P18_c01.jpg scan_box=1110,1789,1452,1847 size=700x119
2026-12-02 09:08:36 UTC  CROP  P19 P19_c01.jpg scan_box=1176,1840,1566,1929 size=700x160
2026-12-02 09:08:36 UTC  CROP  P20 P20_c01.jpg scan_box=1096,1921,1541,1979 size=700x91 on=G04
2026-12-02 09:08:36 UTC  CROP  P25 P25_c01.jpg scan_box=1542,2064,1637,2138 size=700x545
2026-12-02 09:09:15 UTC  CROP  P13 P13_c02.jpg scan_box=1069,1512,1189,1604 size=700x537
2026-12-02 09:09:15 UTC  CROP  P19 P19_c02.jpg scan_box=1469,1854,1564,1908 size=700x398
2026-12-02 09:10:07 UTC  READINGS  places=16 letters=32 seen_sha256=109ab33bb554be06df654fdf6861110a1853ee619006ce54176d822feaf7af5d
2026-12-02 09:11:30 UTC  CROP  X01 X01_c01.jpg scan_box=659,1015,753,1071 size=700x417 on=G02
2026-12-02 09:12:43 UTC  APPLY  places=16 changed=8 page_sha256=8b80cc972a5c5e7e99f4ef2c88c64d2b592e03d35d50fdbbdc50b5e3c4f48171 answers_sha256=9ab36370cdd2abacd08a345dec42294b70b3f7c46fd3b267119fffc8d2ca61b0 unknown_commands=0
2026-12-02 09:12:43 UTC  DONE  all conditions hold
2026-12-02 09:22:32 UTC  DONE  all conditions hold
2026-12-02 09:23:43 UTC  DONE  all conditions hold
```
