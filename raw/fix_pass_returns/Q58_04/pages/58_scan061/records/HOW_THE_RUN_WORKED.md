# How the run worked: Q58_04_58_061

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q58_04_58_061

Page: cote 58, scan 61. Written by tools/done.py from out/progress.log, 2026-12-02 13:29:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 12 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:06:47 UTC  PLACES  places=18 pictures=3 his=0 placed_by_map=18
2026-12-02 13:08:24 UTC  CROP  P01 P01_c01.jpg scan_box=1373,1939,1427,1999 size=630x700 on=G03
2026-12-02 13:08:24 UTC  CROP  P02 P02_c01.jpg scan_box=778,1938,839,2002 size=667x700 on=G03
2026-12-02 13:08:24 UTC  CROP  P03 P03_c01.jpg scan_box=1152,1864,1211,1931 size=616x700 on=G03
2026-12-02 13:08:25 UTC  CROP  P04 P04_c01.jpg scan_box=560,1861,627,1931 size=670x700 on=G03
2026-12-02 13:08:25 UTC  CROP  P05 P05_c01.jpg scan_box=390,1850,466,1929 size=673x700 on=G03
2026-12-02 13:08:25 UTC  CROP  P06 P06_c01.jpg scan_box=70,1865,133,1930 size=678x700 on=G03
2026-12-02 13:08:25 UTC  CROP  P07 P07_c01.jpg scan_box=950,1793,1016,1857 size=700x679 on=G02
2026-12-02 13:08:26 UTC  CROP  P08 P08_c01.jpg scan_box=1324,1725,1426,1789 size=700x439 on=G02
2026-12-02 13:08:26 UTC  CROP  P09 P09_c01.jpg scan_box=1248,1731,1316,1789 size=700x597 on=G02
2026-12-02 13:08:26 UTC  CROP  P10 P10_c01.jpg scan_box=1132,1710,1249,1788 size=700x467 on=G02
2026-12-02 13:08:26 UTC  CROP  P11 P11_c01.jpg scan_box=983,1740,1136,1819 size=700x361 on=G02
2026-12-02 13:08:27 UTC  CROP  P12 P12_c01.jpg scan_box=39,1722,175,1794 size=700x371 on=G02
2026-12-02 13:08:27 UTC  CROP  P13 P13_c01.jpg scan_box=775,1595,827,1666 size=513x700 on=G02
2026-12-02 13:08:27 UTC  CROP  P14 P14_c01.jpg scan_box=491,1581,566,1645 size=700x597 on=G02
2026-12-02 13:08:27 UTC  CROP  P15 P15_c01.jpg scan_box=522,1409,628,1470 size=700x403 on=G02
2026-12-02 13:08:27 UTC  CROP  P16 P16_c01.jpg scan_box=882,1192,1378,1379 size=700x264 on=G02
2026-12-02 13:08:28 UTC  CROP  P16 P16_c02.jpg scan_box=174,1272,443,1380 size=700x281 on=G02
2026-12-02 13:08:28 UTC  CROP  P17 P17_c01.jpg scan_box=728,1029,1318,1212 size=700x217 on=page.jpg
2026-12-02 13:08:28 UTC  CROP  P18 P18_c01.jpg scan_box=873,839,1143,987 size=700x384 on=page.jpg
2026-12-02 13:08:28 UTC  CROP  P18 P18_c02.jpg scan_box=839,539,983,668 size=700x627 on=page.jpg
2026-12-02 13:09:33 UTC  CROP  P17 P17_c02.jpg scan_box=1173,1067,1310,1193 size=700x644 on=page.jpg
2026-12-02 13:09:33 UTC  CROP  P08 P08_c02.jpg scan_box=35,1798,178,1857 size=700x289 on=G02
2026-12-02 13:09:33 UTC  CROP  P12 P12_c02.jpg scan_box=593,1728,766,1800 size=700x291 on=G02
2026-12-02 13:10:47 UTC  READINGS  places=18 letters=36 seen_sha256=6c7201372b23aff02be007e660bf4701dbc90cfea83e0f4592754914784a5802
2026-12-02 13:12:02 UTC  APPLY  places=18 changed=5 page_sha256=f9a9b346617b39cbf45625508e369ffc6ffa7be4fa07a14c5683380911ee7a0b answers_sha256=4b0c6777f5b64d28a4cf8dbf310acea545e5b097d88ed58d02aa7010a85024ee unknown_commands=0
2026-12-02 13:12:02 UTC  DONE  all conditions hold
2026-12-02 13:29:16 UTC  DONE  all conditions hold
```
