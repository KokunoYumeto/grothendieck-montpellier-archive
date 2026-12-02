# How the run worked: Q84_07_84_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q84_07_84_090

Page: cote 84, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 12 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:40:41 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=25
2026-12-02 12:42:32 UTC  CROP  P01 P01_c01.jpg scan_box=934,25,1218,125 size=700x246
2026-12-02 12:42:32 UTC  CROP  P02 P02_c01.jpg scan_box=1196,106,1441,197 size=700x260
2026-12-02 12:42:32 UTC  CROP  P03 P03_c01.jpg scan_box=1280,185,1471,253 size=700x249
2026-12-02 12:42:32 UTC  CROP  P05 P05_c01.jpg scan_box=543,350,935,591 size=700x430
2026-12-02 12:42:33 UTC  CROP  P05 P05_c02.jpg scan_box=1022,382,1578,567 size=700x233
2026-12-02 12:42:33 UTC  CROP  P06 P06_c01.jpg scan_box=652,585,1129,682 size=700x142
2026-12-02 12:42:33 UTC  CROP  P07 P07_c01.jpg scan_box=1265,571,1614,670 size=700x199
2026-12-02 12:42:33 UTC  CROP  P08 P08_c01.jpg scan_box=1158,648,1498,770 size=700x251
2026-12-02 12:42:33 UTC  CROP  P09 P09_c01.jpg scan_box=771,884,1246,994 size=700x162
2026-12-02 12:42:34 UTC  CROP  P11 P11_c01.jpg scan_box=486,1276,803,1375 size=700x219
2026-12-02 12:42:34 UTC  CROP  P13 P13_c01.jpg scan_box=1075,1474,1445,1590 size=700x219
2026-12-02 12:42:34 UTC  CROP  P14 P14_c01.jpg scan_box=236,1640,651,1746 size=700x179
2026-12-02 12:42:34 UTC  CROP  P15 P15_c01.jpg scan_box=644,1639,728,1736 size=606x700
2026-12-02 12:42:35 UTC  CROP  P17 P17_c01.jpg scan_box=252,1730,559,1839 size=700x249
2026-12-02 12:42:35 UTC  CROP  P18 P18_c01.jpg scan_box=288,1828,518,1924 size=700x292
2026-12-02 12:42:35 UTC  CROP  P19 P19_c01.jpg scan_box=535,1820,799,1920 size=700x265
2026-12-02 12:42:35 UTC  CROP  P20 P20_c01.jpg scan_box=909,1791,1571,1926 size=700x143
2026-12-02 12:42:36 UTC  CROP  P23 P23_c01.jpg scan_box=449,2104,645,2202 size=700x350
2026-12-02 12:42:36 UTC  CROP  P24 P24_c01.jpg scan_box=793,2113,1310,2193 size=700x108
2026-12-02 12:42:36 UTC  CROP  P26 P26_c01.jpg scan_box=20,1999,354,2281 size=700x591
2026-12-02 12:42:36 UTC  CROP  P26 P26_c02.jpg scan_box=249,1847,491,2107 size=652x700
2026-12-02 12:44:28 UTC  READINGS  places=19 letters=35 seen_sha256=f4089310ce84e13d3c5f85760fc58f0c3e2a0d786ac77b34a69457df7345f63d
2026-12-02 12:45:31 UTC  CROP  P01 P01_c02.jpg scan_box=754,32,870,122 size=700x543
2026-12-02 12:45:32 UTC  CROP  X01 X01_c01.jpg scan_box=1072,1518,1449,1630 size=700x208 on=G05
2026-12-02 12:48:32 UTC  APPLY  places=19 changed=10 page_sha256=b4f8bacdd1350269c85a19309fd0224d47a27f73edd620fdb222db4f1f01c170 answers_sha256=7d71d50ab0a7ffcb1346763c447e990d16f4e82a19082f15f0987bde8cf7c44b unknown_commands=0
2026-12-02 12:48:33 UTC  DONE  all conditions hold
2026-12-02 13:00:39 UTC  DONE  all conditions hold
```
