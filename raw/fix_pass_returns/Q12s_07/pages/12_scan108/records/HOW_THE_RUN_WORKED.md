# How the run worked: Q12s_07_12_108

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_07_12_108

Page: cote 12, scan 108. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 10 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 10 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| changed, without a close-up | 1 |
| kept, on a close-up | 9 |

Changed without a close-up: X03 (none (G01 x1.00)).

## The log

```
2026-12-02 15:54:14 UTC  PLACES  places=22 pictures=6 his=0 placed_by_map=35
2026-12-02 15:56:05 UTC  CROP  P01 P01_c01.jpg scan_box=294,91,466,141 size=700x203
2026-12-02 15:56:06 UTC  CROP  P03 P03_c01.jpg scan_box=1111,115,1593,178 size=700x91
2026-12-02 15:56:06 UTC  CROP  P06 P06_c01.jpg scan_box=1351,307,1641,384 size=700x186
2026-12-02 15:56:07 UTC  CROP  P08 P08_c01.jpg scan_box=658,392,947,537 size=700x351
2026-12-02 15:56:07 UTC  CROP  P11 P11_c01.jpg scan_box=1022,776,1526,833 size=700x79
2026-12-02 15:56:08 UTC  CROP  P12 P12_c01.jpg scan_box=1050,816,1530,881 size=700x95
2026-12-02 15:56:08 UTC  CROP  P14 P14_c01.jpg scan_box=773,936,1034,1009 size=700x196
2026-12-02 15:56:08 UTC  CROP  P16 P16_c01.jpg scan_box=310,1078,645,1176 size=700x205
2026-12-02 15:56:09 UTC  CROP  P17 P17_c01.jpg scan_box=583,1137,1024,1267 size=700x206
2026-12-02 15:56:09 UTC  CROP  P18 P18_c01.jpg scan_box=296,1369,720,1450 size=700x134
2026-12-02 15:56:10 UTC  CROP  P20 P20_c01.jpg scan_box=720,1369,960,1434 size=700x190
2026-12-02 15:56:10 UTC  CROP  P22 P22_c01.jpg scan_box=319,1565,540,1635 size=700x222
2026-12-02 15:56:11 UTC  CROP  P23 P23_c01.jpg scan_box=996,1533,1088,1607 size=700x563
2026-12-02 15:56:11 UTC  CROP  P25 P25_c01.jpg scan_box=951,1596,1307,1687 size=700x179
2026-12-02 15:56:12 UTC  CROP  P26 P26_c01.jpg scan_box=1116,1639,1641,1728 size=700x119
2026-12-02 15:56:12 UTC  CROP  P27 P27_c01.jpg scan_box=897,1700,1087,1780 size=700x295
2026-12-02 15:56:13 UTC  CROP  P31 P31_c01.jpg scan_box=325,1919,441,1993 size=700x447
2026-12-02 15:56:13 UTC  CROP  P33 P33_c01.jpg scan_box=346,1984,455,2064 size=700x514
2026-12-02 15:56:14 UTC  CROP  P34 P34_c01.jpg scan_box=1024,1921,1236,2010 size=700x294
2026-12-02 15:56:14 UTC  CROP  P36 P36_c01.jpg scan_box=1199,563,1647,762 size=700x311 on=G02
2026-12-02 15:56:15 UTC  CROP  P38 P38_c01.jpg scan_box=11,1751,356,1932 size=700x367 on=G06
2026-12-02 15:56:15 UTC  CROP  P39 P39_c01.jpg scan_box=11,1918,373,2083 size=700x319 on=G06
2026-12-02 15:57:29 UTC  CROP  X01 X01_c01.jpg scan_box=635,1712,809,1787 size=700x302 on=G06
2026-12-02 15:58:26 UTC  READINGS  places=22 letters=25 seen_sha256=493e9c931422b4323618252d5ade137504b1c94c7dfcc37fcbda4c45dbb507dd
2026-12-02 15:59:39 UTC  CROP  P36 P36_c02.jpg scan_box=1518,1180,1573,1249 size=558x700 on=G05
2026-12-02 15:59:39 UTC  CROP  X02 X02_c01.jpg scan_box=1051,822,1257,870 size=700x163 on=G04
2026-12-02 16:03:30 UTC  APPLY  places=22 changed=17 page_sha256=eeb209c4d08c60b838f21d9630aaf2387d9b906bf7f5274a6f043ebbaca5cbd6 answers_sha256=9c8c695a4417f74780b6a3c21698c7e237caf775f9bbb7e0239393f3b55ad7cd unknown_commands=0
2026-12-02 16:03:30 UTC  DONE  all conditions hold
```
