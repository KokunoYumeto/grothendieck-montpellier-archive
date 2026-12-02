# How the run worked: Q76_05_76_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_05_76_028

Page: cote 76, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:36 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=34
2026-12-02 12:34:50 UTC  CROP  P03 P03_c01.jpg scan_box=378,148,430,238 size=404x700
2026-12-02 12:34:50 UTC  CROP  P05 P05_c01.jpg scan_box=1377,157,1561,258 size=700x384
2026-12-02 12:34:50 UTC  CROP  P07 P07_c01.jpg scan_box=1260,252,1352,319 size=700x510
2026-12-02 12:34:50 UTC  CROP  P09 P09_c01.jpg scan_box=882,314,1544,440 size=700x133
2026-12-02 12:34:50 UTC  CROP  P11 P11_c01.jpg scan_box=354,766,473,849 size=700x488
2026-12-02 12:34:51 UTC  CROP  P13 P13_c01.jpg scan_box=621,734,795,820 size=700x346
2026-12-02 12:34:51 UTC  CROP  P16 P16_c01.jpg scan_box=1479,684,1636,772 size=700x392
2026-12-02 12:34:51 UTC  CROP  P17 P17_c01.jpg scan_box=370,831,793,940 size=700x180
2026-12-02 12:34:51 UTC  CROP  P20 P20_c01.jpg scan_box=345,1244,497,1337 size=700x428
2026-12-02 12:34:51 UTC  CROP  P22 P22_c01.jpg scan_box=1191,1179,1632,1290 size=700x176
2026-12-02 12:34:51 UTC  CROP  P23 P23_c01.jpg scan_box=985,1296,1572,1437 size=700x168
2026-12-02 12:34:52 UTC  CROP  P24 P24_c01.jpg scan_box=325,1507,489,1582 size=700x320
2026-12-02 12:34:52 UTC  CROP  P26 P26_c01.jpg scan_box=1219,1435,1478,1550 size=700x311
2026-12-02 12:34:52 UTC  CROP  P27 P27_c01.jpg scan_box=649,1512,1062,1651 size=700x236
2026-12-02 12:34:52 UTC  CROP  P27 P27_c02.jpg scan_box=1043,1512,1604,1622 size=700x137
2026-12-02 12:34:52 UTC  CROP  P34 P34_c01.jpg scan_box=931,2125,1045,2218 size=700x571
2026-12-02 12:34:52 UTC  CROP  P34 P34_c02.jpg scan_box=1204,2170,1469,2285 size=700x304
2026-12-02 12:34:52 UTC  CROP  P21 P21_c01.jpg scan_box=791,1201,1132,1314 size=700x232 on=G03
2026-12-02 12:36:21 UTC  READINGS  places=15 letters=29 seen_sha256=afae7b8a7e0b0bb5d7d467800665b6cf5a3c2dee25a582a62aba0f694395d1eb
2026-12-02 12:38:21 UTC  CROP  P22 P22_c02.jpg scan_box=1331,1191,1631,1276 size=700x198
2026-12-02 12:40:13 UTC  APPLY  places=15 changed=6 page_sha256=1a12c3f5be9da63c385ccdd7fc2ae135fd39ed5fbe5b0adf90b635957106e3e5 answers_sha256=497570fce964731aaba706a800a3bc54c3baf2bee423950183715ded5d6790ef unknown_commands=0
2026-12-02 12:40:14 UTC  DONE  all conditions hold
2026-12-02 12:57:33 UTC  DONE  all conditions hold
```
