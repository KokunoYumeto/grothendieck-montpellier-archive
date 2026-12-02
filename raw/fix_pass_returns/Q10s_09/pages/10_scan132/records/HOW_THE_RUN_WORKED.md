# How the run worked: Q10s_09_10_132

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_09_10_132

Page: cote 10, scan 132. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:55 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=16
2026-12-02 15:49:58 UTC  CROP  P01 P01_c01.jpg scan_box=1117,190,1199,238 size=700x410
2026-12-02 15:49:58 UTC  CROP  P02 P02_c01.jpg scan_box=1516,181,1684,245 size=700x267
2026-12-02 15:49:58 UTC  CROP  P03 P03_c01.jpg scan_box=1070,254,1208,306 size=700x264
2026-12-02 15:49:59 UTC  CROP  P05 P05_c01.jpg scan_box=904,392,1096,446 size=700x197
2026-12-02 15:49:59 UTC  CROP  P06 P06_c01.jpg scan_box=908,456,1070,519 size=700x272
2026-12-02 15:49:59 UTC  CROP  P08 P08_c01.jpg scan_box=358,539,858,592 size=700x74
2026-12-02 15:49:59 UTC  CROP  P09 P09_c01.jpg scan_box=436,614,495,669 size=700x653
2026-12-02 15:49:59 UTC  CROP  P10 P10_c01.jpg scan_box=285,962,360,1016 size=700x504
2026-12-02 15:50:00 UTC  CROP  P11 P11_c01.jpg scan_box=422,960,630,1019 size=700x199
2026-12-02 15:50:00 UTC  CROP  P12 P12_c01.jpg scan_box=1371,1387,1425,1438 size=700x661
2026-12-02 15:50:00 UTC  CROP  P13 P13_c01.jpg scan_box=344,1528,449,1586 size=700x387
2026-12-02 15:50:00 UTC  CROP  P14 P14_c01.jpg scan_box=1302,1523,1378,1585 size=700x571
2026-12-02 15:50:00 UTC  CROP  P15 P15_c01.jpg scan_box=911,1598,981,1657 size=700x590
2026-12-02 15:50:00 UTC  CROP  P16 P16_c01.jpg scan_box=1156,1629,1328,1729 size=700x407
2026-12-02 15:50:01 UTC  CROP  P16 P16_c02.jpg scan_box=1468,1632,1597,1733 size=700x548
2026-12-02 15:50:59 UTC  READINGS  places=16 letters=31 seen_sha256=ff8b0813d6d7cb36eb5085261b82d6e165a2c53e8c9d7506c4e60ba0e683818e
2026-12-02 15:51:12 UTC  CROP  X01 X01_c01.jpg scan_box=1309,253,1555,319 size=700x188 on=G01
2026-12-02 15:51:12 UTC  CROP  P16 P16_c03.jpg scan_box=794,1720,1559,1796 size=700x70
2026-12-02 15:51:12 UTC  CROP  P16 P16_c04.jpg scan_box=713,1804,839,1860 size=700x311
2026-12-02 15:53:04 UTC  APPLY  places=16 changed=5 page_sha256=e35aaa24bfbee0cee0080d4cc4df64e826c6cf9fde9c1630c051c723faf73936 answers_sha256=a09c305d491ff90dfdad4515e1d7941ad348fc8a593f2dddafdeee044c3a9aa3 unknown_commands=0
2026-12-02 15:53:04 UTC  DONE  all conditions hold
```
