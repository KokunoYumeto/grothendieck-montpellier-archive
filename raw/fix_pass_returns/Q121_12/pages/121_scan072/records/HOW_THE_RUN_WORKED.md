# How the run worked: Q121_12_121_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_12_121_072

Page: cote 121, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 09:51:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 4 |
| SKELETON | 8 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 21 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 16 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:31:53 UTC  PLACES  places=27 pictures=7 his=0 placed_by_map=43
2026-12-02 09:33:19 UTC  CROP  P01 P01_c01.jpg scan_box=1398,69,1505,147 size=700x510
2026-12-02 09:33:19 UTC  CROP  P02 P02_c01.jpg scan_box=1493,16,1666,145 size=700x522
2026-12-02 09:33:19 UTC  CROP  P03 P03_c01.jpg scan_box=281,196,540,314 size=700x319
2026-12-02 09:33:19 UTC  CROP  P04 P04_c01.jpg scan_box=423,233,561,303 size=700x355
2026-12-02 09:33:19 UTC  CROP  P05 P05_c01.jpg scan_box=871,316,1046,383 size=700x268
2026-12-02 09:33:19 UTC  CROP  P07 P07_c01.jpg scan_box=1387,306,1468,379 size=700x631
2026-12-02 09:33:19 UTC  CROP  P11 P11_c01.jpg scan_box=1042,466,1317,551 size=700x216
2026-12-02 09:33:20 UTC  CROP  P12 P12_c01.jpg scan_box=1303,544,1653,650 size=700x212
2026-12-02 09:33:20 UTC  CROP  P13 P13_c01.jpg scan_box=906,633,1245,733 size=700x206
2026-12-02 09:33:20 UTC  CROP  P15 P15_c01.jpg scan_box=277,962,469,1035 size=700x266
2026-12-02 09:33:20 UTC  CROP  P17 P17_c01.jpg scan_box=1257,928,1655,1032 size=700x183
2026-12-02 09:33:20 UTC  CROP  P19 P19_c01.jpg scan_box=901,1049,1190,1114 size=700x157
2026-12-02 09:33:21 UTC  CROP  P21 P21_c01.jpg scan_box=1449,1025,1604,1106 size=700x366
2026-12-02 09:33:21 UTC  CROP  P22 P22_c01.jpg scan_box=749,1228,884,1309 size=700x420
2026-12-02 09:33:21 UTC  CROP  P29 P29_c01.jpg scan_box=286,1714,513,1799 size=700x262
2026-12-02 09:33:21 UTC  CROP  P30 P30_c01.jpg scan_box=544,1707,676,1790 size=700x440
2026-12-02 09:33:21 UTC  CROP  P33 P33_c01.jpg scan_box=429,1857,1143,1962 size=700x103
2026-12-02 09:33:21 UTC  CROP  P34 P34_c01.jpg scan_box=1073,1818,1366,1886 size=700x162
2026-12-02 09:33:22 UTC  CROP  P34 P34_c02.jpg scan_box=1362,1813,1632,1888 size=700x194
2026-12-02 09:33:22 UTC  CROP  P35 P35_c01.jpg scan_box=336,1962,488,2070 size=700x497
2026-12-02 09:33:22 UTC  CROP  P38 P38_c01.jpg scan_box=280,2149,522,2245 size=700x278
2026-12-02 09:33:22 UTC  CROP  P39 P39_c01.jpg scan_box=681,2186,770,2242 size=700x440
2026-12-02 09:33:22 UTC  CROP  P40 P40_c01.jpg scan_box=1182,2135,1287,2201 size=700x440
2026-12-02 09:33:23 UTC  CROP  P41 P41_c01.jpg scan_box=833,2195,907,2262 size=700x634
2026-12-02 09:33:23 UTC  CROP  P42 P42_c01.jpg scan_box=1510,2176,1621,2262 size=700x542
2026-12-02 09:34:51 UTC  READINGS  places=27 letters=54 seen_sha256=3471ba227fbc5787c9c8426fae06fdb7dc87cd1a0838033891e44b9fd0f660b1
2026-12-02 09:36:36 UTC  CROP  P10 P10_c01.jpg scan_box=635,492,730,552 size=700x442
2026-12-02 09:36:36 UTC  CROP  P20 P20_c01.jpg scan_box=812,1079,1192,1154 size=700x138
2026-12-02 09:36:36 UTC  CROP  P39 P39_c02.jpg scan_box=681,2158,771,2216 size=700x451
2026-12-02 09:36:36 UTC  CROP  P33 P33_c02.jpg scan_box=429,1903,781,1955 size=700x103
2026-12-02 09:38:01 UTC  APPLY  places=27 changed=10 page_sha256=411def7fee19ceef3795e1341721ea895096b5290327eec7332989a921e33427 answers_sha256=8833061f3dfcf864451c45dfae12f7550eaa78af8d51e315eab8e4e260c3ab33 unknown_commands=0
2026-12-02 09:38:01 UTC  DONE  all conditions hold
2026-12-02 09:51:24 UTC  DONE  all conditions hold
```
