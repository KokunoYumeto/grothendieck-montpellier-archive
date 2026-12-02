# How the run worked: Q18_06_18_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_06_18_029

Page: cote 18, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SKELETON | 9 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:10 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=21
2026-12-02 11:49:18 UTC  CROP  P02 P02_c01.jpg scan_box=237,398,346,464 size=700x424
2026-12-02 11:49:18 UTC  CROP  P03 P03_c01.jpg scan_box=1392,348,1649,447 size=700x270
2026-12-02 11:49:18 UTC  CROP  P04 P04_c01.jpg scan_box=687,493,961,604 size=700x284
2026-12-02 11:49:18 UTC  CROP  P05 P05_c01.jpg scan_box=250,631,435,738 size=700x405
2026-12-02 11:49:18 UTC  CROP  P06 P06_c01.jpg scan_box=798,730,944,822 size=700x441
2026-12-02 11:49:18 UTC  CROP  P07 P07_c01.jpg scan_box=1313,710,1520,818 size=700x365
2026-12-02 11:49:19 UTC  CROP  P08 P08_c01.jpg scan_box=258,850,529,937 size=700x225
2026-12-02 11:49:19 UTC  CROP  P09 P09_c01.jpg scan_box=1002,951,1149,1051 size=700x476
2026-12-02 11:49:19 UTC  CROP  P10 P10_c01.jpg scan_box=718,1054,1022,1153 size=700x228
2026-12-02 11:49:19 UTC  CROP  P11 P11_c01.jpg scan_box=1423,1042,1562,1139 size=700x488
2026-12-02 11:49:19 UTC  CROP  P12 P12_c01.jpg scan_box=288,1340,644,1428 size=700x173 on=G03
2026-12-02 11:49:49 UTC  CROP  P13 P13_c01.jpg scan_box=833,1303,1114,1399 size=700x239
2026-12-02 11:49:50 UTC  CROP  P14 P14_c01.jpg scan_box=685,1402,916,1534 size=700x400
2026-12-02 11:49:50 UTC  CROP  P15 P15_c01.jpg scan_box=989,1407,1070,1498 size=623x700
2026-12-02 11:49:50 UTC  CROP  P16 P16_c01.jpg scan_box=287,1553,537,1662 size=700x305
2026-12-02 11:49:50 UTC  CROP  P17 P17_c01.jpg scan_box=1314,1431,1667,1520 size=700x176
2026-12-02 11:49:50 UTC  CROP  P17 P17_c02.jpg scan_box=929,1508,1524,1600 size=700x108
2026-12-02 11:49:51 UTC  CROP  P18 P18_c01.jpg scan_box=641,1598,1166,1740 size=700x189
2026-12-02 11:49:51 UTC  CROP  P19 P19_c01.jpg scan_box=658,1751,1151,1904 size=700x217
2026-12-02 11:49:51 UTC  CROP  P20 P20_c01.jpg scan_box=812,1854,1071,1937 size=700x224
2026-12-02 11:49:51 UTC  CROP  P21 P21_c01.jpg scan_box=1029,1911,1244,1999 size=700x287
2026-12-02 11:51:09 UTC  READINGS  places=20 letters=38 seen_sha256=402a778b55f98462269b7d14a47cb7b8c7b0d41f156ea4795bc0b616aaa9dd36
2026-12-02 11:54:05 UTC  APPLY  places=20 changed=6 page_sha256=5b8978515433186f351da0bb9993629f5ccad467fc9de607f8547cdede2d6043 answers_sha256=3fe88220b4a1f074fbc66c411305d83742006fe7354d30df65314c3e9e2cb78b unknown_commands=0
2026-12-02 11:54:05 UTC  DONE  all conditions hold
2026-12-02 12:04:51 UTC  DONE  all conditions hold
```
