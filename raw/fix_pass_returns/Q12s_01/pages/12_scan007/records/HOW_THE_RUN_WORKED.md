# How the run worked: Q12s_01_12_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_01_12_007

Page: cote 12, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 15:53:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:25 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=16
2026-12-02 15:49:21 UTC  CROP  P02 P02_c01.jpg scan_box=914,126,1053,198 size=700x363
2026-12-02 15:49:21 UTC  CROP  P03 P03_c01.jpg scan_box=911,264,1150,368 size=700x305
2026-12-02 15:49:21 UTC  CROP  P04 P04_c01.jpg scan_box=1441,251,1580,329 size=700x393
2026-12-02 15:49:21 UTC  CROP  P07 P07_c01.jpg scan_box=493,1342,773,1440 size=700x245
2026-12-02 15:49:22 UTC  CROP  P08 P08_c01.jpg scan_box=1089,1344,1341,1439 size=700x264
2026-12-02 15:49:22 UTC  CROP  P11 P11_c01.jpg scan_box=246,1755,371,1824 size=700x386
2026-12-02 15:49:22 UTC  CROP  P13 P13_c01.jpg scan_box=229,1842,304,1930 size=597x700
2026-12-02 15:49:22 UTC  CROP  P14 P14_c01.jpg scan_box=345,1832,581,1916 size=700x249
2026-12-02 15:49:22 UTC  CROP  P16 P16_c01.jpg scan_box=934,1811,1151,1916 size=700x339
2026-12-02 15:49:23 UTC  CROP  P18 P18_c01.jpg scan_box=327,1787,810,1878 size=700x132 on=G04
2026-12-02 15:49:23 UTC  CROP  P19 P19_c01.jpg scan_box=711,1755,1194,1871 size=700x168 on=G04
2026-12-02 15:49:23 UTC  CROP  P19 P19_c02.jpg scan_box=1114,1749,1524,1870 size=700x207 on=G04
2026-12-02 15:49:23 UTC  CROP  P22 P22_c01.jpg scan_box=1088,1753,1547,1931 size=700x271 on=page.jpg
2026-12-02 15:51:45 UTC  READINGS  places=14 letters=17 seen_sha256=ad9d3d566ed0e51c4411f16af79806be30d8f737abbcbfb95599050c87c90452
2026-12-02 15:52:13 UTC  CROP  X01 X01_c01.jpg scan_box=1362,1899,1578,1998 size=700x321 on=G04
2026-12-02 15:52:13 UTC  CROP  P19 P19_c03.jpg scan_box=1320,1774,1469,1840 size=700x310 on=G04
2026-12-02 15:52:13 UTC  CROP  P18 P18_c02.jpg scan_box=724,1754,889,1827 size=700x310 on=G04
2026-12-02 15:53:56 UTC  APPLY  places=14 changed=6 page_sha256=a6ee41118dd022b929675c042d4f5616611d0e3ddb9bd66cb7bd6eb975fabbc3 answers_sha256=da62f6cb2940817ad72ab5c97699afadf1726b52aac6a6795a2c664791665527 unknown_commands=0
2026-12-02 15:53:56 UTC  DONE  all conditions hold
```
