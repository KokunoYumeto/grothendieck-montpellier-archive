# How the run worked: Q150s_01_150_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150s_01_150_020

Page: cote 150, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 16:33:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:24:31 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=24
2026-12-02 16:24:53 UTC  CROP  P01 P01_c01.jpg scan_box=701,192,1240,303 size=700x144 on=G01
2026-12-02 16:24:54 UTC  CROP  P03 P03_c01.jpg scan_box=676,403,884,491 size=700x296 on=G01
2026-12-02 16:24:54 UTC  CROP  P04 P04_c01.jpg scan_box=1030,398,1145,477 size=700x481 on=G01
2026-12-02 16:24:54 UTC  CROP  P07 P07_c01.jpg scan_box=1063,598,1345,704 size=700x263 on=G01
2026-12-02 16:24:54 UTC  CROP  P07 P07_c02.jpg scan_box=1344,605,1625,712 size=700x267 on=G01
2026-12-02 16:24:54 UTC  CROP  P08 P08_c01.jpg scan_box=344,757,473,827 size=700x380 on=G02
2026-12-02 16:24:54 UTC  CROP  P09 P09_c01.jpg scan_box=742,723,833,817 size=678x700 on=G02
2026-12-02 16:24:55 UTC  CROP  P10 P10_c01.jpg scan_box=892,744,993,823 size=700x548 on=G02
2026-12-02 16:24:55 UTC  CROP  X01 X01_c01.jpg scan_box=1472,753,1626,843 size=700x409 on=G02
2026-12-02 16:24:55 UTC  CROP  P13 P13_c01.jpg scan_box=524,1077,799,1166 size=700x227 on=G03
2026-12-02 16:24:55 UTC  CROP  P14 P14_c01.jpg scan_box=868,1050,1480,1169 size=700x136 on=G03
2026-12-02 16:24:55 UTC  CROP  P16 P16_c01.jpg scan_box=437,1185,659,1298 size=700x356 on=G03
2026-12-02 16:24:55 UTC  CROP  P18 P18_c01.jpg scan_box=465,1302,552,1378 size=700x611 on=G03
2026-12-02 16:24:56 UTC  CROP  P19 P19_c01.jpg scan_box=599,1305,765,1391 size=700x363 on=G03
2026-12-02 16:24:56 UTC  CROP  P22 P22_c01.jpg scan_box=755,1531,986,1661 size=700x394 on=G04
2026-12-02 16:24:56 UTC  CROP  P23 P23_c01.jpg scan_box=1219,1530,1489,1728 size=700x513 on=G04
2026-12-02 16:24:56 UTC  CROP  P26 P26_c01.jpg scan_box=7,2288,104,2360 size=700x520 on=page.jpg
2026-12-02 16:25:32 UTC  READINGS  places=15 letters=19 seen_sha256=6e4fcfcd7d17620849dbbf39a85bf369b2a801b150ae2aade1038afc872e0205
2026-12-02 16:32:12 UTC  APPLY  places=15 changed=8 page_sha256=458a5d9354bf00ccf3e703b2f67c1af3a60415b086a40cd821929836ec1854c6 answers_sha256=d98861511aaf6d8d5a8f24145b004335910d58255f05512e7ba22a1d5049ff58 unknown_commands=0
2026-12-02 16:32:12 UTC  DONE  all conditions hold
2026-12-02 16:33:29 UTC  DONE  all conditions hold
```
