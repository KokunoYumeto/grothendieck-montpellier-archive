# How the run worked: Q91_10_91_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_10_91_067

Page: cote 91, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 12:50:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 9 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| kept, on a close-up | 2 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:18:15 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=17
2026-12-02 12:19:29 UTC  CROP  P01 P01_c01.jpg scan_box=1305,88,1545,186 size=700x286
2026-12-02 12:19:29 UTC  CROP  P01 P01_c02.jpg scan_box=272,197,461,291 size=700x348
2026-12-02 12:19:30 UTC  CROP  P06 P06_c01.jpg scan_box=938,576,1390,662 size=700x133
2026-12-02 12:19:30 UTC  CROP  P08 P08_c01.jpg scan_box=263,717,586,824 size=700x232
2026-12-02 12:19:30 UTC  CROP  P10 P10_c01.jpg scan_box=1209,1357,1334,1438 size=700x454
2026-12-02 12:19:30 UTC  CROP  P11 P11_c01.jpg scan_box=1388,1352,1737,1455 size=700x207
2026-12-02 12:19:31 UTC  CROP  P12 P12_c01.jpg scan_box=684,1460,790,1544 size=700x555
2026-12-02 12:19:31 UTC  CROP  P13 P13_c01.jpg scan_box=1570,1461,1721,1580 size=700x552
2026-12-02 12:19:31 UTC  CROP  P14 P14_c01.jpg scan_box=858,1532,1233,1674 size=700x265
2026-12-02 12:19:31 UTC  CROP  P15 P15_c01.jpg scan_box=1336,1842,1756,1967 size=700x208 on=G03
2026-12-02 12:19:32 UTC  CROP  P18 P18_c01.jpg scan_box=19,640,519,1056 size=700x582 on=page.jpg
2026-12-02 12:19:32 UTC  CROP  P18 P18_c02.jpg scan_box=3,776,440,1196 size=700x673 on=page.jpg
2026-12-02 12:19:32 UTC  CROP  P19 P19_c01.jpg scan_box=7,956,519,1380 size=700x580 on=page.jpg
2026-12-02 12:19:32 UTC  CROP  P19 P19_c02.jpg scan_box=15,1116,551,1548 size=700x564 on=page.jpg
2026-12-02 12:21:36 UTC  READINGS  places=13 letters=26 seen_sha256=c05a2f9213891d6e46a2dde67049fc4c53309243e3ec28894c77f3dd546856c9
2026-12-02 12:22:43 UTC  CROP  P15 P15_c02.jpg scan_box=892,1819,1269,1954 size=700x251 on=G03
2026-12-02 12:22:43 UTC  CROP  X01 X01_c01.jpg scan_box=1002,89,1103,174 size=700x589 on=G01
2026-12-02 12:22:43 UTC  CROP  X02 X02_c01.jpg scan_box=806,200,934,286 size=700x470 on=G01
2026-12-02 12:22:43 UTC  CROP  X03 X03_c01.jpg scan_box=678,322,813,419 size=700x503 on=G01
2026-12-02 12:22:43 UTC  CROP  X04 X04_c01.jpg scan_box=1401,448,1531,534 size=700x463 on=G01
2026-12-02 12:22:44 UTC  CROP  X05 X05_c01.jpg scan_box=1414,564,1544,636 size=700x388 on=G01
2026-12-02 12:22:44 UTC  CROP  X06 X06_c01.jpg scan_box=894,848,1007,956 size=700x669 on=page.jpg
2026-12-02 12:22:44 UTC  CROP  X07 X07_c01.jpg scan_box=426,1271,537,1377 size=700x668 on=G02
2026-12-02 12:22:44 UTC  CROP  X08 X08_c01.jpg scan_box=1327,1473,1497,1567 size=700x387 on=G02
2026-12-02 12:24:21 UTC  APPLY  places=13 changed=17 page_sha256=cca4e139fa6369455024ac8f84240c3317a9129aa0f82beb4fc6d5ed9048b5f0 answers_sha256=bc358e9baee02d84007cd498769611213ba7a874fd9436fa1b2b93c9ae5a0b11 unknown_commands=0
2026-12-02 12:24:21 UTC  DONE  all conditions hold
2026-12-02 12:50:02 UTC  DONE  all conditions hold
```
