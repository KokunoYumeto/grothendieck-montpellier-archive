# How the run worked: Q85_18_85_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_18_85_098

Page: cote 85, scan 98. Written by tools/done.py from out/progress.log, 2026-12-02 12:49:59 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:16:04 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=11
2026-12-02 12:19:15 UTC  CROP  P01 P01_c01.jpg scan_box=12,208,238,298 size=700x279
2026-12-02 12:19:15 UTC  CROP  P01 P01_c02.jpg scan_box=326,228,645,351 size=700x270
2026-12-02 12:19:15 UTC  CROP  P01 P01_c03.jpg scan_box=415,410,619,623 size=670x700 on=G02
2026-12-02 12:19:15 UTC  CROP  P02 P02_c01.jpg scan_box=1038,59,1111,132 size=700x700
2026-12-02 12:19:15 UTC  CROP  P03 P03_c01.jpg scan_box=1098,19,1430,141 size=700x257
2026-12-02 12:19:16 UTC  CROP  P04 P04_c01.jpg scan_box=1528,51,1644,145 size=700x567
2026-12-02 12:19:16 UTC  CROP  P05 P05_c01.jpg scan_box=1207,155,1498,248 size=700x224 on=G01
2026-12-02 12:19:16 UTC  CROP  P05 P05_c02.jpg scan_box=1445,475,1617,637 size=700x659
2026-12-02 12:19:16 UTC  CROP  P06 P06_c01.jpg scan_box=983,737,1055,865 size=394x700
2026-12-02 12:19:16 UTC  CROP  P07 P07_c01.jpg scan_box=414,1382,791,1629 size=700x459 on=G03
2026-12-02 12:19:16 UTC  CROP  P07 P07_c02.jpg scan_box=139,1733,481,1850 size=700x239 on=G03
2026-12-02 12:19:17 UTC  CROP  P08 P08_c01.jpg scan_box=747,979,1322,1163 size=700x224 on=G02
2026-12-02 12:19:17 UTC  CROP  P08 P08_c02.jpg scan_box=759,1192,1177,1287 size=700x159
2026-12-02 12:19:17 UTC  CROP  P08 P08_c03.jpg scan_box=937,1400,1567,1559 size=700x177
2026-12-02 12:19:17 UTC  CROP  P09 P09_c01.jpg scan_box=792,1633,1149,1761 size=700x251
2026-12-02 12:19:17 UTC  CROP  P11 P11_c01.jpg scan_box=125,1993,423,2115 size=700x287
2026-12-02 12:19:17 UTC  CROP  P12 P12_c01.jpg scan_box=428,1863,557,2125 size=345x700 on=G04
2026-12-02 12:19:18 UTC  CROP  P13 P13_c01.jpg scan_box=992,1982,1226,2087 size=700x314
2026-12-02 12:19:18 UTC  CROP  P14 P14_c01.jpg scan_box=709,188,942,399 size=700x634 on=G01
2026-12-02 12:23:27 UTC  CROP  P01 P01_c04.jpg scan_box=26,535,162,639 size=700x535 on=G02
2026-12-02 12:23:27 UTC  CROP  P09 P09_c02.jpg scan_box=817,1771,943,1858 size=700x483 on=G04
2026-12-02 12:28:00 UTC  READINGS  places=14 letters=28 seen_sha256=387f0e769b414b5428358e094a55bcfdb7359065a4fb0fa37d100a0b4d493d05
2026-12-02 12:33:26 UTC  CROP  P01 P01_c05.jpg scan_box=423,116,659,422 size=540x700
2026-12-02 12:47:35 UTC  APPLY  places=14 changed=11 page_sha256=60ca2420ed027c9972b52c057d103c613024d3a526b9788aa71f5bbd5cd65442 answers_sha256=0dce703edd0e22cfa1898e242e85c8ba2e021b9217ffdf7a0245c51a8f622931 unknown_commands=0
2026-12-02 12:47:35 UTC  DONE  all conditions hold
2026-12-02 12:49:59 UTC  DONE  all conditions hold
```
