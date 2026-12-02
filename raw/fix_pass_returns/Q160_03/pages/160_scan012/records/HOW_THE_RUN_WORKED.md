# How the run worked: Q160_03_160_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q160_03_160_012

Page: cote 160, scan 12. Written by tools/done.py from out/progress.log, 2026-12-02 09:17:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 9 |
| low | 6 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: P02 (none (G01 x0.96)).

## The log

```
2026-12-02 08:40:03 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=28
2026-12-02 08:42:17 UTC  CROP  P03 P03_c01.jpg scan_box=314,236,679,323 size=700x167
2026-12-02 08:42:17 UTC  CROP  P04 P04_c01.jpg scan_box=700,257,783,344 size=668x700
2026-12-02 08:42:17 UTC  CROP  P05 P05_c01.jpg scan_box=417,345,779,431 size=700x166
2026-12-02 08:42:18 UTC  CROP  P08 P08_c01.jpg scan_box=1064,519,1500,634 size=700x185
2026-12-02 08:42:18 UTC  CROP  P09 P09_c01.jpg scan_box=347,574,534,633 size=700x221
2026-12-02 08:42:18 UTC  CROP  P11 P11_c01.jpg scan_box=1294,632,1520,688 size=700x173
2026-12-02 08:42:18 UTC  CROP  P12 P12_c01.jpg scan_box=898,714,1105,776 size=700x210
2026-12-02 08:42:18 UTC  CROP  P12 P12_c02.jpg scan_box=1188,699,1319,760 size=700x326
2026-12-02 08:42:18 UTC  CROP  P13 P13_c01.jpg scan_box=495,818,796,899 size=700x188
2026-12-02 08:42:19 UTC  CROP  P16 P16_c01.jpg scan_box=693,1100,1124,1189 size=700x145
2026-12-02 08:42:19 UTC  CROP  P16 P16_c02.jpg scan_box=1258,1096,1620,1187 size=700x176
2026-12-02 08:42:19 UTC  CROP  P17 P17_c01.jpg scan_box=668,1225,873,1280 size=700x188
2026-12-02 08:42:19 UTC  CROP  P18 P18_c01.jpg scan_box=1021,1304,1316,1438 size=700x318
2026-12-02 08:42:19 UTC  CROP  P18 P18_c02.jpg scan_box=1385,1307,1680,1522 size=700x510
2026-12-02 08:42:19 UTC  CROP  P20 P20_c01.jpg scan_box=1466,1532,1511,1594 size=508x700
2026-12-02 08:42:20 UTC  CROP  P25 P25_c01.jpg scan_box=848,2141,1204,2240 size=700x195
2026-12-02 08:42:20 UTC  CROP  P28 P28_c01.jpg scan_box=1235,2237,1311,2307 size=700x645
2026-12-02 08:44:35 UTC  READINGS  places=17 letters=34 seen_sha256=700dc868bad43bbb637d9a2b8e21053f2d1168e155df5849e47612e0baf5eace
2026-12-02 08:46:00 UTC  CROP  X01 X01_c01.jpg scan_box=723,141,813,190 size=700x381 on=G01
2026-12-02 08:48:09 UTC  APPLY  places=17 changed=9 page_sha256=bb718c47d2f48aa9035721cca16d60626b0632aa3c6e57949823ec8310aef86e answers_sha256=a8d10698db50d7d60642a6a0a2bf9960ecc3049f1999c7a81758fd30e138e6f4 unknown_commands=0
2026-12-02 08:48:09 UTC  DONE  all conditions hold
2026-12-02 09:17:35 UTC  DONE  all conditions hold
```
