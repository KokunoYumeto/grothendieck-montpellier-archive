# How the run worked: Q62_16_62_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q62_16_62_050

Page: cote 62, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 09:07:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 8 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:35:33 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=30
2026-12-02 08:45:13 UTC  CROP  P01 P01_c01.jpg scan_box=212,75,561,171 size=700x193
2026-12-02 08:45:13 UTC  CROP  P02 P02_c01.jpg scan_box=350,177,436,230 size=700x431
2026-12-02 08:45:13 UTC  CROP  P04 P04_c01.jpg scan_box=1344,229,1527,279 size=700x191
2026-12-02 08:45:14 UTC  CROP  P05 P05_c01.jpg scan_box=297,555,392,616 size=700x449
2026-12-02 08:45:14 UTC  CROP  P06 P06_c01.jpg scan_box=467,533,679,590 size=700x188
2026-12-02 08:45:14 UTC  CROP  P07 P07_c01.jpg scan_box=671,490,738,546 size=700x585
2026-12-02 08:45:14 UTC  CROP  P08 P08_c01.jpg scan_box=833,490,1197,604 size=700x219
2026-12-02 08:45:15 UTC  CROP  P10 P10_c01.jpg scan_box=604,630,763,693 size=700x277
2026-12-02 08:45:15 UTC  CROP  P11 P11_c01.jpg scan_box=1202,597,1312,661 size=700x407
2026-12-02 08:45:15 UTC  CROP  P12 P12_c01.jpg scan_box=263,708,798,839 size=700x171
2026-12-02 08:45:15 UTC  CROP  P12 P12_c02.jpg scan_box=792,704,1126,841 size=700x287
2026-12-02 08:45:16 UTC  CROP  P13 P13_c01.jpg scan_box=1031,639,1626,804 size=700x194 on=page.jpg
2026-12-02 08:45:16 UTC  CROP  P17 P17_c01.jpg scan_box=897,1156,1059,1244 size=700x380
2026-12-02 08:45:16 UTC  CROP  P17 P17_c02.jpg scan_box=1212,1141,1463,1229 size=700x245
2026-12-02 08:45:16 UTC  CROP  P18 P18_c01.jpg scan_box=800,1605,933,1692 size=700x458
2026-12-02 08:45:17 UTC  CROP  P19 P19_c01.jpg scan_box=1111,1557,1576,1687 size=700x196 on=page.jpg
2026-12-02 08:45:17 UTC  CROP  P20 P20_c01.jpg scan_box=570,1709,1048,1782 size=700x107
2026-12-02 08:45:17 UTC  CROP  P22 P22_c01.jpg scan_box=1049,1766,1661,1879 size=700x129
2026-12-02 08:45:17 UTC  CROP  P24 P24_c01.jpg scan_box=1166,1896,1460,1996 size=700x238
2026-12-02 08:45:17 UTC  CROP  P27 P27_c01.jpg scan_box=341,2054,481,2119 size=700x325
2026-12-02 08:45:18 UTC  CROP  P28 P28_c01.jpg scan_box=845,2047,1000,2104 size=700x257
2026-12-02 08:45:18 UTC  CROP  P30 P30_c01.jpg scan_box=377,2097,478,2137 size=700x277
2026-12-02 08:45:18 UTC  CROP  P30 P30_c02.jpg scan_box=547,2090,768,2138 size=700x152
2026-12-02 08:45:18 UTC  CROP  P31 P31_c01.jpg scan_box=30,592,216,829 size=549x700 on=G02
2026-12-02 08:50:31 UTC  CROP  P08 P08_c02.jpg scan_box=727,526,831,590 size=700x431
2026-12-02 08:52:00 UTC  READINGS  places=22 letters=42 seen_sha256=c573b46ee115a9b22ce111798f4c2b337eb5ed8c79f939541daa2ca29003d30b
2026-12-02 08:55:48 UTC  CROP  X01 X01_c01.jpg scan_box=1586,1915,1663,1962 size=700x427 on=G05
2026-12-02 09:05:48 UTC  APPLY  places=22 changed=13 page_sha256=aa4b04be13c643d38b8ce3ddc19290cc51e4208d8c16f289ff3838307936b97f answers_sha256=8fc11310b4c1a500376ac021fe08bf907dfcd7dcde5d6f82434bfcb3c2350ad4 unknown_commands=0
2026-12-02 09:05:49 UTC  DONE  all conditions hold
2026-12-02 09:07:29 UTC  DONE  all conditions hold
```
