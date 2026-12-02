# How the run worked: Q19_08_19_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_08_19_042

Page: cote 19, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 25 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

25 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 9 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 17 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:11:41 UTC  PLACES  places=25 pictures=6 his=0 placed_by_map=25
2026-12-02 12:13:29 UTC  CROP  P01 P01_c01.jpg scan_box=54,61,205,182 size=700x561
2026-12-02 12:13:29 UTC  CROP  P03 P03_c01.jpg scan_box=507,58,842,182 size=700x259
2026-12-02 12:13:29 UTC  CROP  P04 P04_c01.jpg scan_box=1088,206,1222,284 size=700x407
2026-12-02 12:13:29 UTC  CROP  P07 P07_c01.jpg scan_box=834,582,931,634 size=700x375
2026-12-02 12:13:30 UTC  CROP  P08 P08_c01.jpg scan_box=1072,583,1313,631 size=700x139
2026-12-02 12:13:30 UTC  CROP  P09 P09_c01.jpg scan_box=309,666,698,735 size=700x124
2026-12-02 12:13:30 UTC  CROP  P10 P10_c01.jpg scan_box=760,654,935,710 size=700x224
2026-12-02 12:13:30 UTC  CROP  P11 P11_c01.jpg scan_box=1293,848,1611,907 size=700x130
2026-12-02 12:13:31 UTC  CROP  P12 P12_c01.jpg scan_box=1493,938,1629,1025 size=700x448
2026-12-02 12:13:31 UTC  CROP  P14 P14_c01.jpg scan_box=1285,1109,1338,1176 size=554x700
2026-12-02 12:13:31 UTC  CROP  P16 P16_c01.jpg scan_box=1477,1286,1653,1360 size=700x294
2026-12-02 12:13:31 UTC  CROP  P16 P16_c02.jpg scan_box=313,1378,867,1462 size=700x106
2026-12-02 12:13:32 UTC  CROP  P17 P17_c01.jpg scan_box=578,1488,779,1543 size=700x192
2026-12-02 12:13:32 UTC  CROP  P19 P19_c01.jpg scan_box=344,1689,600,1765 size=700x208
2026-12-02 12:13:32 UTC  CROP  P21 P21_c01.jpg scan_box=1364,1666,1663,1754 size=700x206
2026-12-02 12:13:32 UTC  CROP  P22 P22_c01.jpg scan_box=925,1773,1062,1844 size=700x363
2026-12-02 12:13:33 UTC  CROP  P24 P24_c01.jpg scan_box=1105,1860,1657,1956 size=700x122
2026-12-02 12:13:33 UTC  CROP  P25 P25_c01.jpg scan_box=579,1995,788,2068 size=700x244
2026-12-02 12:14:13 UTC  CROP  P25 P25_c02.jpg scan_box=786,2005,919,2058 size=700x279
2026-12-02 12:14:13 UTC  CROP  P05 P05_c01.jpg scan_box=297,399,648,471 size=700x144
2026-12-02 12:14:13 UTC  CROP  P18 P18_c01.jpg scan_box=306,1585,389,1658 size=700x616
2026-12-02 12:14:13 UTC  CROP  P13 P13_c01.jpg scan_box=324,1117,472,1192 size=700x355
2026-12-02 12:15:35 UTC  READINGS  places=25 letters=50 seen_sha256=4f250714b8961420ae2a5445bf5e3602a2f0b34d3dd7afc40534fff5268d2df6
2026-12-02 12:17:21 UTC  CROP  P24 P24_c02.jpg scan_box=1220,1925,1406,1984 size=700x222
2026-12-02 12:17:21 UTC  CROP  P06 P06_c01.jpg scan_box=920,377,1086,461 size=700x354
2026-12-02 12:17:21 UTC  CROP  P15 P15_c01.jpg scan_box=480,1212,703,1278 size=700x207
2026-12-02 12:19:37 UTC  APPLY  places=25 changed=9 page_sha256=f5e54f8482667e44f06ad96bf0f200433808e9b8d113aca831ad9754d78d7bf6 answers_sha256=2cdce3d2ecef22c19b30a831c7841825623dfc40c68691eea52ae24786dc0ec1 unknown_commands=0
2026-12-02 12:19:37 UTC  DONE  all conditions hold
2026-12-02 12:51:35 UTC  DONE  all conditions hold
```
