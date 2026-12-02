# How the run worked: Q76_07_76_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_07_76_039

Page: cote 76, scan 39. Written by tools/done.py from out/progress.log, 2026-12-02 12:20:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:59:19 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=24
2026-12-02 12:00:44 UTC  CROP  P01 P01_c01.jpg scan_box=459,18,698,124 size=700x310
2026-12-02 12:00:44 UTC  CROP  P03 P03_c01.jpg scan_box=332,160,429,265 size=647x700
2026-12-02 12:00:44 UTC  CROP  P04 P04_c01.jpg scan_box=566,175,777,236 size=700x202
2026-12-02 12:00:45 UTC  CROP  P05 P05_c01.jpg scan_box=633,276,754,402 size=672x700
2026-12-02 12:00:45 UTC  CROP  P08 P08_c01.jpg scan_box=900,515,1119,582 size=700x214
2026-12-02 12:00:45 UTC  CROP  P10 P10_c01.jpg scan_box=1313,489,1635,594 size=700x228
2026-12-02 12:00:45 UTC  CROP  P12 P12_c01.jpg scan_box=387,844,853,951 size=700x161
2026-12-02 12:00:45 UTC  CROP  P12 P12_c02.jpg scan_box=389,945,830,1032 size=700x138
2026-12-02 12:00:46 UTC  CROP  P13 P13_c01.jpg scan_box=800,1316,1129,1390 size=700x157
2026-12-02 12:00:46 UTC  CROP  P15 P15_c01.jpg scan_box=396,1589,563,1659 size=700x293
2026-12-02 12:00:46 UTC  CROP  P16 P16_c01.jpg scan_box=752,1791,1110,1919 size=700x250
2026-12-02 12:00:46 UTC  CROP  P16 P16_c02.jpg scan_box=1417,1717,1657,1804 size=700x254
2026-12-02 12:00:46 UTC  CROP  P17 P17_c01.jpg scan_box=815,1908,1093,1995 size=700x219
2026-12-02 12:00:47 UTC  CROP  P18 P18_c01.jpg scan_box=1140,1923,1229,1991 size=700x535
2026-12-02 12:00:47 UTC  CROP  P20 P20_c01.jpg scan_box=547,2041,791,2177 size=700x390
2026-12-02 12:00:47 UTC  CROP  P21 P21_c01.jpg scan_box=797,2097,1031,2176 size=700x236
2026-12-02 12:00:47 UTC  CROP  P23 P23_c01.jpg scan_box=1360,2190,1662,2272 size=700x190
2026-12-02 12:02:20 UTC  CROP  X01 X01_c01.jpg scan_box=1385,412,1589,495 size=700x285 on=G01
2026-12-02 12:02:20 UTC  CROP  P23 P23_c02.jpg scan_box=1359,2192,1487,2267 size=700x410
2026-12-02 12:03:16 UTC  READINGS  places=15 letters=30 seen_sha256=ef43c9da891e4b7d0b74c05aec0724ebd4821c72f01ddb70d0e0fef051a44994
2026-12-02 12:05:49 UTC  APPLY  places=15 changed=5 page_sha256=f8cd647a927a892e3e5319ef89ba7d0330caf64338b64b3a181c5a10881d7ba8 answers_sha256=04f6616b88a88932d0c5fc2a53819e49b75d78de2269c9886e86d4fa03bc8796 unknown_commands=0
2026-12-02 12:05:49 UTC  DONE  all conditions hold
2026-12-02 12:20:36 UTC  DONE  all conditions hold
```
