# How the run worked: Q161x3_05_161-3_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x3_05_161-3_027

Page: cote 161-3, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 09:02:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 14 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:19:20 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=21
2026-12-02 08:20:58 UTC  CROP  P01 P01_c01.jpg scan_box=597,58,658,115 size=700x654
2026-12-02 08:20:58 UTC  CROP  P02 P02_c01.jpg scan_box=653,55,883,121 size=700x201
2026-12-02 08:20:59 UTC  CROP  P03 P03_c01.jpg scan_box=1197,67,1330,142 size=700x395
2026-12-02 08:20:59 UTC  CROP  P04 P04_c01.jpg scan_box=602,111,753,179 size=700x315
2026-12-02 08:20:59 UTC  CROP  P05 P05_c01.jpg scan_box=1318,137,1405,186 size=700x394
2026-12-02 08:20:59 UTC  CROP  P06 P06_c01.jpg scan_box=1481,121,1683,190 size=700x239
2026-12-02 08:20:59 UTC  CROP  P07 P07_c01.jpg scan_box=640,167,700,246 size=532x700
2026-12-02 08:20:59 UTC  CROP  P08 P08_c01.jpg scan_box=590,409,725,470 size=700x316
2026-12-02 08:21:00 UTC  CROP  P10 P10_c01.jpg scan_box=1252,396,1305,456 size=618x700
2026-12-02 08:21:00 UTC  CROP  P12 P12_c01.jpg scan_box=382,737,576,819 size=700x296
2026-12-02 08:21:00 UTC  CROP  P15 P15_c01.jpg scan_box=718,888,787,942 size=700x548
2026-12-02 08:21:00 UTC  CROP  P16 P16_c01.jpg scan_box=1003,1007,1091,1067 size=700x477
2026-12-02 08:21:00 UTC  CROP  P17 P17_c01.jpg scan_box=318,1198,641,1275 size=700x167
2026-12-02 08:21:00 UTC  CROP  P18 P18_c01.jpg scan_box=778,1272,1208,1379 size=700x174
2026-12-02 08:21:00 UTC  CROP  P19 P19_c01.jpg scan_box=643,1412,747,1462 size=700x337
2026-12-02 08:21:01 UTC  CROP  P20 P20_c01.jpg scan_box=749,1400,988,1471 size=700x208
2026-12-02 08:21:01 UTC  CROP  P21 P21_c01.jpg scan_box=1500,1345,1711,1421 size=700x252
2026-12-02 08:21:01 UTC  CROP  P22 P22_c01.jpg scan_box=41,169,472,325 size=700x253 on=G01
2026-12-02 08:22:39 UTC  READINGS  places=18 letters=36 seen_sha256=7d641c96e69a77f6dc33f49abfb13d23cf9e6d9274225c18ad9af8fc17d9e059
2026-12-02 08:23:47 UTC  CROP  P21 P21_c02.jpg scan_box=1621,1356,1686,1411 size=700x592
2026-12-02 08:23:47 UTC  CROP  P22 P22_c02.jpg scan_box=353,171,454,224 size=700x367 on=G01
2026-12-02 08:23:47 UTC  CROP  P22 P22_c03.jpg scan_box=115,254,178,318 size=689x700 on=G01
2026-12-02 08:23:48 UTC  CROP  P04 P04_c02.jpg scan_box=1571,70,1711,133 size=700x315
2026-12-02 08:25:24 UTC  APPLY  places=18 changed=5 page_sha256=36ecc532e4753b64412b604372a005364c4f7a96cb03094a30106b1edd2b23be answers_sha256=0ef898e7c16ca7693e1e563eab9996c88fcc332af5199d2000bfeed525c9db8f unknown_commands=0
2026-12-02 08:25:24 UTC  DONE  all conditions hold
2026-12-02 09:01:07 UTC  DONE  all conditions hold
2026-12-02 09:02:07 UTC  DONE  all conditions hold
```
