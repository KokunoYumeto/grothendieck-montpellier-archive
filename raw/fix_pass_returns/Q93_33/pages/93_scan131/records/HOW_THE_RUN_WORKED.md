# How the run worked: Q93_33_93_131

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_33_93_131

Page: cote 93, scan 131. Written by tools/done.py from out/progress.log, 2026-12-02 09:48:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 7 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 8 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 20 |
| changed, without a close-up | 1 |
| kept, on a close-up | 8 |

Changed without a close-up: P03 (none (G01 x1.00)).

## The log

```
2026-12-02 09:11:10 UTC  PLACES  places=21 pictures=7 his=0 placed_by_map=30
2026-12-02 09:11:56 UTC  CROP  P01 P01_c01.jpg scan_box=772,47,1039,105 size=700x152
2026-12-02 09:11:56 UTC  CROP  P02 P02_c01.jpg scan_box=1050,99,1141,157 size=700x446
2026-12-02 09:11:57 UTC  CROP  P04 P04_c01.jpg scan_box=1259,298,1438,396 size=700x383
2026-12-02 09:11:57 UTC  CROP  P05 P05_c01.jpg scan_box=973,430,1062,508 size=700x613
2026-12-02 09:11:57 UTC  CROP  P08 P08_c01.jpg scan_box=1097,545,1229,612 size=700x355
2026-12-02 09:11:57 UTC  CROP  P10 P10_c01.jpg scan_box=771,695,1144,775 size=700x150 on=G03
2026-12-02 09:11:57 UTC  CROP  P12 P12_c01.jpg scan_box=294,860,743,933 size=700x114
2026-12-02 09:11:58 UTC  CROP  P13 P13_c01.jpg scan_box=282,939,545,1017 size=700x208
2026-12-02 09:11:58 UTC  CROP  P15 P15_c01.jpg scan_box=953,1146,1060,1208 size=700x406
2026-12-02 09:11:58 UTC  CROP  P16 P16_c01.jpg scan_box=841,1182,1408,1265 size=700x102
2026-12-02 09:11:58 UTC  CROP  P17 P17_c01.jpg scan_box=407,1318,1133,1418 size=700x96
2026-12-02 09:11:58 UTC  CROP  P18 P18_c01.jpg scan_box=1022,1391,1213,1463 size=700x264
2026-12-02 09:11:59 UTC  CROP  P20 P20_c01.jpg scan_box=1058,1502,1289,1582 size=700x242
2026-12-02 09:11:59 UTC  CROP  P21 P21_c01.jpg scan_box=1119,1573,1206,1645 size=700x579
2026-12-02 09:11:59 UTC  CROP  P23 P23_c01.jpg scan_box=1205,1630,1449,1737 size=700x307
2026-12-02 09:11:59 UTC  CROP  P24 P24_c01.jpg scan_box=928,1784,1106,1874 size=700x354
2026-12-02 09:11:59 UTC  CROP  P25 P25_c01.jpg scan_box=379,1942,486,2003 size=700x399
2026-12-02 09:12:00 UTC  CROP  P28 P28_c01.jpg scan_box=1293,2030,1395,2091 size=700x419
2026-12-02 09:12:00 UTC  CROP  P29 P29_c01.jpg scan_box=979,2091,1142,2147 size=700x240
2026-12-02 09:12:00 UTC  CROP  P30 P30_c01.jpg scan_box=324,2149,453,2204 size=700x298
2026-12-02 09:12:01 UTC  CROP  X01 X01_c01.jpg scan_box=475,747,787,853 size=700x238 on=G03
2026-12-02 09:13:17 UTC  CROP  P17 P17_c02.jpg scan_box=604,1324,811,1398 size=700x250
2026-12-02 09:13:17 UTC  CROP  P28 P28_c02.jpg scan_box=320,2088,469,2160 size=700x338
2026-12-02 09:14:01 UTC  READINGS  places=21 letters=38 seen_sha256=4bedc904dd4bf2141ba8326eb1a580461023a3c351b16dcfc2561893f9ecfcb7
2026-12-02 09:15:31 UTC  CROP  X02 X02_c01.jpg scan_box=694,81,1141,174 size=700x146 on=G01
2026-12-02 09:15:31 UTC  CROP  X03 X03_c01.jpg scan_box=1002,535,1072,611 size=645x700 on=G02
2026-12-02 09:15:31 UTC  CROP  X04 X04_c01.jpg scan_box=735,619,815,688 size=700x604 on=G02
2026-12-02 09:15:31 UTC  CROP  X05 X05_c01.jpg scan_box=1200,1391,1285,1466 size=700x618 on=G04
2026-12-02 09:15:32 UTC  CROP  X06 X06_c01.jpg scan_box=982,1924,1059,1995 size=700x645 on=G07
2026-12-02 09:15:32 UTC  CROP  X07 X07_c01.jpg scan_box=339,1324,800,1423 size=700x150 on=G04
2026-12-02 09:15:32 UTC  CROP  X08 X08_c01.jpg scan_box=1152,1938,1400,2014 size=700x215 on=G07
2026-12-02 09:17:00 UTC  APPLY  places=21 changed=21 page_sha256=fe6b69c1a357139e8b81b97513eb2eb1105bcc6d93825f0be4cf4f2b0380b62f answers_sha256=5ebffba710243348174b85a590f55c767ac925ff9d1b7104372464517096d143 unknown_commands=0
2026-12-02 09:17:01 UTC  DONE  all conditions hold
2026-12-02 09:48:25 UTC  DONE  all conditions hold
```
