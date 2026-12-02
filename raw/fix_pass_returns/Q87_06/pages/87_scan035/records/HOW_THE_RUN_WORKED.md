# How the run worked: Q87_06_87_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_06_87_035

Page: cote 87, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 23 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

23 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 4 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 7 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:25:56 UTC  PLACES  places=23 pictures=6 his=0 placed_by_map=28
2026-12-02 09:27:37 UTC  CROP  P01 P01_c01.jpg scan_box=405,114,965,213 size=700x124
2026-12-02 09:27:38 UTC  CROP  P01 P01_c02.jpg scan_box=816,118,1174,183 size=700x127
2026-12-02 09:27:38 UTC  CROP  P04 P04_c01.jpg scan_box=590,454,1016,607 size=700x251
2026-12-02 09:27:38 UTC  CROP  P05 P05_c01.jpg scan_box=1287,882,1557,959 size=700x200
2026-12-02 09:27:38 UTC  CROP  P06 P06_c01.jpg scan_box=1426,924,1536,996 size=700x458
2026-12-02 09:27:38 UTC  CROP  P07 P07_c01.jpg scan_box=1539,887,1677,982 size=700x482
2026-12-02 09:27:38 UTC  CROP  P09 P09_c01.jpg scan_box=1446,1009,1657,1084 size=700x249
2026-12-02 09:27:38 UTC  CROP  P10 P10_c01.jpg scan_box=1027,1074,1401,1151 size=700x144
2026-12-02 09:27:39 UTC  CROP  P11 P11_c01.jpg scan_box=1450,1156,1633,1220 size=700x245
2026-12-02 09:27:39 UTC  CROP  P13 P13_c01.jpg scan_box=1070,1269,1634,1360 size=700x113
2026-12-02 09:27:39 UTC  CROP  P14 P14_c01.jpg scan_box=1094,1348,1258,1410 size=700x265
2026-12-02 09:27:39 UTC  CROP  P15 P15_c01.jpg scan_box=342,1391,945,1489 size=700x114
2026-12-02 09:27:39 UTC  CROP  P16 P16_c01.jpg scan_box=446,1409,792,1498 size=700x180
2026-12-02 09:27:39 UTC  CROP  P17 P17_c01.jpg scan_box=344,1433,925,1500 size=700x81
2026-12-02 09:27:40 UTC  CROP  P19 P19_c01.jpg scan_box=997,1435,1213,1539 size=700x337
2026-12-02 09:27:40 UTC  CROP  P20 P20_c01.jpg scan_box=1150,1534,1366,1622 size=700x285
2026-12-02 09:27:40 UTC  CROP  P21 P21_c01.jpg scan_box=646,1732,765,1832 size=700x588
2026-12-02 09:27:40 UTC  CROP  P22 P22_c01.jpg scan_box=525,1945,869,2020 size=700x153
2026-12-02 09:27:40 UTC  CROP  P23 P23_c01.jpg scan_box=345,2041,440,2117 size=700x560
2026-12-02 09:27:40 UTC  CROP  P24 P24_c01.jpg scan_box=1064,1973,1428,2062 size=700x171
2026-12-02 09:27:40 UTC  CROP  P25 P25_c01.jpg scan_box=340,2087,449,2150 size=700x405
2026-12-02 09:27:41 UTC  CROP  P27 P27_c01.jpg scan_box=357,2105,464,2172 size=700x438
2026-12-02 09:27:41 UTC  CROP  P28 P28_c01.jpg scan_box=359,2157,480,2252 size=700x550
2026-12-02 09:27:41 UTC  CROP  X01 X01_c01.jpg scan_box=19,2032,357,2147 size=700x238 on=G06
2026-12-02 09:29:33 UTC  CROP  P26 P26_c01.jpg scan_box=544,2051,783,2136 size=700x249
2026-12-02 09:30:11 UTC  READINGS  places=23 letters=46 seen_sha256=b60591f23f51cc0f4ea76cb51ce985c3ab314198ae43b6dd4474ee0f6efc931f
2026-12-02 09:38:16 UTC  APPLY  places=23 changed=12 page_sha256=a683830a1146a5fe6112b05fa411ccb2211ca23dd9488caba839b0223e8584f8 answers_sha256=d330962086326b5a6f9c4deb29e1424336e3bcbf45d3bc5801872ed40018fa5c unknown_commands=0
2026-12-02 09:38:17 UTC  DONE  all conditions hold
2026-12-02 09:48:37 UTC  DONE  all conditions hold
```
