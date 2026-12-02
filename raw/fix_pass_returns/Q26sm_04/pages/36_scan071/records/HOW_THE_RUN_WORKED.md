# How the run worked: Q26sm_04_36_071

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q26sm_04_36_071

Page: cote 36, scan 71. Written by tools/done.py from out/progress.log, 2026-12-02 16:34:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 9 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:58:24 UTC  PLACES  places=15 pictures=8 his=0 placed_by_map=23
2026-12-02 16:00:47 UTC  CROP  P02 P02_c01.jpg scan_box=1301,119,1516,191 size=700x234
2026-12-02 16:00:47 UTC  CROP  P03 P03_c01.jpg scan_box=283,175,511,255 size=700x246
2026-12-02 16:00:48 UTC  CROP  P03 P03_c02.jpg scan_box=505,173,794,255 size=700x199
2026-12-02 16:00:48 UTC  CROP  P06 P06_c01.jpg scan_box=1210,302,1367,381 size=700x352
2026-12-02 16:00:48 UTC  CROP  P07 P07_c01.jpg scan_box=460,475,626,630 size=700x654
2026-12-02 16:00:48 UTC  CROP  P07 P07_c02.jpg scan_box=666,467,928,575 size=700x289
2026-12-02 16:00:48 UTC  CROP  P11 P11_c01.jpg scan_box=470,903,813,1001 size=700x200
2026-12-02 16:00:48 UTC  CROP  P13 P13_c01.jpg scan_box=693,974,1257,1074 size=700x124
2026-12-02 16:00:49 UTC  CROP  P14 P14_c01.jpg scan_box=1542,1102,1640,1188 size=700x614
2026-12-02 16:00:49 UTC  CROP  P15 P15_c01.jpg scan_box=1215,1245,1441,1329 size=700x260
2026-12-02 16:00:49 UTC  CROP  P16 P16_c01.jpg scan_box=404,1414,736,1530 size=700x245
2026-12-02 16:00:49 UTC  CROP  P17 P17_c01.jpg scan_box=457,1521,943,1601 size=700x115
2026-12-02 16:00:49 UTC  CROP  P22 P22_c01.jpg scan_box=945,1863,1070,1944 size=700x454
2026-12-02 16:00:49 UTC  CROP  P23 P23_c01.jpg scan_box=574,1943,884,2105 size=700x366
2026-12-02 16:00:49 UTC  CROP  P24 P24_c01.jpg scan_box=7,955,434,1214 size=700x425 on=page.jpg
2026-12-02 16:00:50 UTC  CROP  P27 P27_c01.jpg scan_box=19,1351,259,1553 size=700x589
2026-12-02 16:02:31 UTC  CROP  P15 P15_c02.jpg scan_box=288,1270,748,1363 size=700x142
2026-12-02 16:02:31 UTC  CROP  P11 P11_c02.jpg scan_box=665,907,952,994 size=700x212
2026-12-02 16:03:32 UTC  READINGS  places=15 letters=16 seen_sha256=6f68638acaa8628742f2f00f96be64cd4a2b6e42f9dbd5cfda657713ec4ba2ec
2026-12-02 16:05:35 UTC  CROP  P25 P25_c01.jpg scan_box=171,793,383,903 size=700x363 on=G03
2026-12-02 16:05:35 UTC  CROP  X01 X01_c01.jpg scan_box=1128,732,1341,845 size=700x371 on=G02
2026-12-02 16:05:35 UTC  CROP  X02 X02_c01.jpg scan_box=1432,763,1651,852 size=700x284 on=G02
2026-12-02 16:05:36 UTC  CROP  X03 X03_c01.jpg scan_box=1435,879,1649,958 size=700x258 on=G03
2026-12-02 16:05:36 UTC  CROP  X04 X04_c01.jpg scan_box=988,1558,1209,1637 size=700x250 on=G05
2026-12-02 16:05:36 UTC  CROP  X05 X05_c01.jpg scan_box=1295,1626,1487,1788 size=700x591 on=G05
2026-12-02 16:29:24 UTC  APPLY-STOPPED  row P13: the choice is open, so the reading is a doubt mark \unsure{a|b} with the readings the ink allows, the favoured first; it is ''.
2026-12-02 16:29:33 UTC  APPLY  places=15 changed=11 page_sha256=3184c6f61521f0e08a9792ebffb101bf0fbaa27750c6d407762e5c362dcf6a83 answers_sha256=e5aeb3f126adad9f12e418db2d507cdcce8f1cd135c1a88978c587c51e6bef5c unknown_commands=0
2026-12-02 16:29:34 UTC  DONE  all conditions hold
2026-12-02 16:34:55 UTC  DONE  all conditions hold
```
