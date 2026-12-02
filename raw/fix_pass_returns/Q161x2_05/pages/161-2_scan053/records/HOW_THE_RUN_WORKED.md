# How the run worked: Q161x2_05_161-2_053

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x2_05_161-2_053

Page: cote 161-2, scan 53. Written by tools/done.py from out/progress.log, 2026-12-02 08:49:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 12 |

| decided by | places |
|---|---|
| INK | 9 |
| SKELETON | 4 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 9 |
| low | 4 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:33:27 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=17
2026-12-02 08:34:12 UTC  CROP  P01 P01_c01.jpg scan_box=143,196,837,273 size=700x78 on=G02
2026-12-02 08:34:12 UTC  CROP  P02 P02_c01.jpg scan_box=745,310,1215,381 size=700x106
2026-12-02 08:34:12 UTC  CROP  P04 P04_c01.jpg scan_box=709,582,821,640 size=700x362
2026-12-02 08:34:12 UTC  CROP  P05 P05_c01.jpg scan_box=727,653,951,711 size=700x181
2026-12-02 08:34:12 UTC  CROP  P06 P06_c01.jpg scan_box=1271,630,1485,697 size=700x219
2026-12-02 08:34:13 UTC  CROP  P07 P07_c01.jpg scan_box=567,802,861,871 size=700x164
2026-12-02 08:34:13 UTC  CROP  P08 P08_c01.jpg scan_box=892,959,1294,1067 size=700x188
2026-12-02 08:34:13 UTC  CROP  P09 P09_c01.jpg scan_box=1239,1262,1704,1439 size=700x266 on=G05
2026-12-02 08:34:13 UTC  CROP  P10 P10_c01.jpg scan_box=40,1228,229,1379 size=700x559
2026-12-02 08:34:13 UTC  CROP  P11 P11_c01.jpg scan_box=51,1378,178,1480 size=700x562 on=G05
2026-12-02 08:34:13 UTC  CROP  P12 P12_c01.jpg scan_box=375,1282,640,1331 size=700x129
2026-12-02 08:34:13 UTC  CROP  P13 P13_c01.jpg scan_box=281,1464,639,1525 size=700x119
2026-12-02 08:34:14 UTC  CROP  P14 P14_c01.jpg scan_box=255,1492,1049,1569 size=700x68
2026-12-02 08:34:14 UTC  CROP  P15 P15_c01.jpg scan_box=128,1601,370,1657 size=700x162 on=G06
2026-12-02 08:34:14 UTC  CROP  P16 P16_c01.jpg scan_box=975,1610,1434,1678 size=700x104 on=G06
2026-12-02 08:34:14 UTC  CROP  P17 P17_c01.jpg scan_box=962,1680,1401,1758 size=700x124
2026-12-02 08:34:14 UTC  CROP  P18 P18_c01.jpg scan_box=1141,1849,1664,1936 size=700x116 on=G06
2026-12-02 08:34:14 UTC  CROP  P19 P19_c01.jpg scan_box=923,24,1294,117 size=700x175 on=G01
2026-12-02 08:34:15 UTC  CROP  P20 P20_c01.jpg scan_box=1367,289,1709,388 size=700x203 on=G02
2026-12-02 08:34:15 UTC  CROP  P21 P21_c01.jpg scan_box=880,1198,1060,1425 size=555x700 on=G05
2026-12-02 08:34:15 UTC  CROP  P22 P22_c01.jpg scan_box=901,1544,1351,1625 size=700x126 on=G06
2026-12-02 08:35:10 UTC  READINGS  places=21 letters=40 seen_sha256=a1d68c6b20e355e390d2951ed58891ebdf076b3ecb4d843523aa3f177fab1a4d
2026-12-02 08:36:18 UTC  CROP  P09 P09_c02.jpg scan_box=1279,1057,1688,1255 size=700x339 on=G04
2026-12-02 08:36:19 UTC  CROP  P14 P14_c02.jpg scan_box=588,1498,1028,1618 size=700x191 on=G06
2026-12-02 08:36:19 UTC  CROP  P16 P16_c02.jpg scan_box=119,1661,482,1746 size=700x164 on=G06
2026-12-02 08:36:19 UTC  CROP  P17 P17_c02.jpg scan_box=113,1733,623,1815 size=700x113 on=G06
2026-12-02 08:36:19 UTC  CROP  P19 P19_c02.jpg scan_box=1549,81,1709,188 size=700x468 on=G01
2026-12-02 08:41:15 UTC  APPLY  places=21 changed=10 page_sha256=147cba86c60ee7eed818edeb1b9ae0f4ee6609ae7c297be0b94d31410fc19fcb answers_sha256=66bf3c2b7bb1f0715e69a9b60d9b75b0c95c04342a9d0816aa5a9bcc1a8ce5a8 unknown_commands=0
2026-12-02 08:41:15 UTC  DONE  all conditions hold
2026-12-02 08:49:37 UTC  DONE  all conditions hold
```
