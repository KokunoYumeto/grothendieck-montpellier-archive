# How the run worked: Q46_02_46_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_02_46_060

Page: cote 46, scan 60. Written by tools/done.py from out/progress.log, 2026-12-03 12:02:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:58:07 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=22
2026-12-03 11:58:44 UTC  CROP  P01 P01_c01.jpg scan_box=322,86,702,156 size=700x129
2026-12-03 11:58:44 UTC  CROP  P04 P04_c01.jpg scan_box=1223,157,1697,258 size=700x149
2026-12-03 11:58:44 UTC  CROP  P05 P05_c01.jpg scan_box=724,270,833,341 size=700x456
2026-12-03 11:58:45 UTC  CROP  P07 P07_c01.jpg scan_box=1239,493,1443,580 size=700x299
2026-12-03 11:58:45 UTC  CROP  P08 P08_c01.jpg scan_box=756,592,1001,682 size=700x257
2026-12-03 11:58:45 UTC  CROP  P09 P09_c01.jpg scan_box=1481,536,1796,656 size=700x267
2026-12-03 11:58:45 UTC  CROP  P10 P10_c01.jpg scan_box=277,692,554,787 size=700x240
2026-12-03 11:58:45 UTC  CROP  P10 P10_c02.jpg scan_box=502,694,741,774 size=700x234
2026-12-03 11:58:45 UTC  CROP  P11 P11_c01.jpg scan_box=914,830,1079,877 size=700x199
2026-12-03 11:58:45 UTC  CROP  P13 P13_c01.jpg scan_box=432,1030,812,1098 size=700x125
2026-12-03 11:58:46 UTC  CROP  P14 P14_c01.jpg scan_box=1328,1478,1468,1539 size=700x305
2026-12-03 11:58:46 UTC  CROP  P15 P15_c01.jpg scan_box=1103,1551,1493,1660 size=700x196
2026-12-03 11:58:46 UTC  CROP  P16 P16_c01.jpg scan_box=1513,1592,1728,1655 size=700x205
2026-12-03 11:58:46 UTC  CROP  P17 P17_c01.jpg scan_box=840,1714,1062,1813 size=700x312
2026-12-03 11:58:46 UTC  CROP  P18 P18_c01.jpg scan_box=707,1857,1025,1936 size=700x174
2026-12-03 11:58:46 UTC  CROP  P19 P19_c01.jpg scan_box=341,2024,585,2110 size=700x247
2026-12-03 11:58:47 UTC  CROP  P21 P21_c01.jpg scan_box=367,2114,593,2178 size=700x198
2026-12-03 11:59:48 UTC  READINGS  places=16 letters=29 seen_sha256=0ac28f652b3c55038eeca0b1cc0c88f6f75d5e4e7f0d42bb1ba6e256d0dabf51
2026-12-03 12:01:08 UTC  CROP  X01 X01_c01.jpg scan_box=1015,1191,1682,1295 size=700x109 on=page.jpg
2026-12-03 12:01:09 UTC  CROP  X02 X02_c01.jpg scan_box=337,1295,999,1392 size=700x103 on=page.jpg
2026-12-03 12:01:09 UTC  CROP  X03 X03_c01.jpg scan_box=975,1287,1533,1388 size=700x127 on=page.jpg
2026-12-03 12:02:01 UTC  APPLY  places=16 changed=10 page_sha256=8104ac76148e4fbdd9bf1e44ee73567e11828bde9e32873cfc00d881bc7cd627 answers_sha256=a72ea4be1dfea1cec88120cd7a55ae12b0d1ce4b5cdba94b6d747e3e394faca1 unknown_commands=0
2026-12-03 12:02:01 UTC  DONE  all conditions hold
```
