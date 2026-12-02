# How the run worked: Q98_05_98_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_05_98_034

Page: cote 98, scan 34. Written by tools/done.py from out/progress.log, 2026-12-02 12:09:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:38:05 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=18
2026-12-02 11:39:03 UTC  CROP  P02 P02_c01.jpg scan_box=1119,198,1554,334 size=700x219
2026-12-02 11:39:04 UTC  CROP  P03 P03_c01.jpg scan_box=279,296,414,388 size=700x477
2026-12-02 11:39:04 UTC  CROP  P04 P04_c01.jpg scan_box=1503,351,1607,419 size=700x458
2026-12-02 11:39:04 UTC  CROP  P06 P06_c01.jpg scan_box=857,363,1079,464 size=700x318
2026-12-02 11:39:04 UTC  CROP  P07 P07_c01.jpg scan_box=1148,482,1448,564 size=700x191
2026-12-02 11:39:04 UTC  CROP  P08 P08_c01.jpg scan_box=538,878,754,945 size=700x217
2026-12-02 11:39:05 UTC  CROP  P09 P09_c01.jpg scan_box=1348,1110,1611,1192 size=700x218
2026-12-02 11:39:05 UTC  CROP  P10 P10_c01.jpg scan_box=339,1323,484,1457 size=700x647 on=page.jpg
2026-12-02 11:39:05 UTC  CROP  P11 P11_c01.jpg scan_box=252,1615,441,1706 size=700x337
2026-12-02 11:39:05 UTC  CROP  P12 P12_c01.jpg scan_box=500,1600,866,1702 size=700x195
2026-12-02 11:39:05 UTC  CROP  P13 P13_c01.jpg scan_box=892,1626,1142,1734 size=700x302
2026-12-02 11:39:05 UTC  CROP  P15 P15_c01.jpg scan_box=827,1787,1254,1860 size=700x120
2026-12-02 11:39:06 UTC  CROP  P16 P16_c01.jpg scan_box=1038,1862,1234,1930 size=700x243
2026-12-02 11:39:06 UTC  CROP  P17 P17_c01.jpg scan_box=1502,1944,1636,2041 size=700x507
2026-12-02 11:39:06 UTC  CROP  P18 P18_c01.jpg scan_box=336,2000,931,2094 size=700x111
2026-12-02 11:40:03 UTC  READINGS  places=15 letters=30 seen_sha256=22da442b917bd5789ded7c200202140c841cb700074535a6fe41b9b08692706d
2026-12-02 11:41:50 UTC  APPLY  places=15 changed=5 page_sha256=68b1d341daae0a263a78918f214ba31d584d6d90894bfb5947a588e04c98b886 answers_sha256=21ccf2da19b551ceaf863685db133bbd6f13b0441ce7a72f7e3a7867f14da6e9 unknown_commands=0
2026-12-02 11:41:50 UTC  DONE  all conditions hold
2026-12-02 12:08:23 UTC  DONE  all conditions hold
2026-12-02 12:09:11 UTC  DONE  all conditions hold
```
