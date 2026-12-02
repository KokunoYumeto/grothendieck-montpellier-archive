# How the run worked: Q93_12_93_209

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_12_93_209

Page: cote 93, scan 209. Written by tools/done.py from out/progress.log, 2026-12-02 09:34:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 11 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 15 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:15:00 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=26
2026-12-02 09:16:41 UTC  CROP  P01 P01_c01.jpg scan_box=1047,26,1380,138 size=700x235
2026-12-02 09:16:41 UTC  CROP  P02 P02_c01.jpg scan_box=1168,127,1334,182 size=700x232
2026-12-02 09:16:41 UTC  CROP  P03 P03_c01.jpg scan_box=978,191,1202,287 size=700x300
2026-12-02 09:16:41 UTC  CROP  P04 P04_c01.jpg scan_box=635,348,863,421 size=700x224
2026-12-02 09:16:41 UTC  CROP  P06 P06_c01.jpg scan_box=597,421,711,495 size=700x454
2026-12-02 09:16:41 UTC  CROP  P08 P08_c01.jpg scan_box=256,544,674,669 size=700x209
2026-12-02 09:16:42 UTC  CROP  P08 P08_c02.jpg scan_box=729,528,1097,623 size=700x181
2026-12-02 09:16:42 UTC  CROP  P08 P08_c03.jpg scan_box=1180,513,1656,624 size=700x163
2026-12-02 09:16:42 UTC  CROP  P10 P10_c01.jpg scan_box=853,851,1105,970 size=700x331
2026-12-02 09:16:42 UTC  CROP  P10 P10_c02.jpg scan_box=509,884,829,970 size=700x188
2026-12-02 09:16:42 UTC  CROP  P13 P13_c01.jpg scan_box=272,1226,370,1333 size=641x700
2026-12-02 09:16:42 UTC  CROP  P14 P14_c01.jpg scan_box=515,1302,858,1392 size=700x184
2026-12-02 09:16:42 UTC  CROP  P15 P15_c01.jpg scan_box=891,1320,1129,1384 size=700x188
2026-12-02 09:16:43 UTC  CROP  P16 P16_c01.jpg scan_box=739,1495,848,1573 size=700x501
2026-12-02 09:16:43 UTC  CROP  P17 P17_c01.jpg scan_box=558,1570,843,1643 size=700x179
2026-12-02 09:16:43 UTC  CROP  P18 P18_c01.jpg scan_box=1115,1549,1166,1603 size=661x700
2026-12-02 09:16:43 UTC  CROP  P19 P19_c01.jpg scan_box=1230,1541,1631,1629 size=700x154
2026-12-02 09:16:43 UTC  CROP  P19 P19_c02.jpg scan_box=307,1650,547,1737 size=700x254
2026-12-02 09:16:43 UTC  CROP  P20 P20_c01.jpg scan_box=1286,1617,1663,1697 size=700x149
2026-12-02 09:16:44 UTC  CROP  P21 P21_c01.jpg scan_box=308,1705,1157,1822 size=700x96
2026-12-02 09:16:44 UTC  CROP  P22 P22_c01.jpg scan_box=1241,1693,1412,1775 size=700x336
2026-12-02 09:16:44 UTC  CROP  P23 P23_c01.jpg scan_box=1130,1770,1624,1873 size=700x146
2026-12-02 09:16:44 UTC  CROP  P27 P27_c01.jpg scan_box=369,495,667,577 size=700x193 on=G02
2026-12-02 09:16:44 UTC  CROP  P28 P28_c01.jpg scan_box=967,934,1144,1038 size=700x411 on=G03
2026-12-02 09:18:25 UTC  CROP  P08 P08_c04.jpg scan_box=726,531,858,604 size=700x387
2026-12-02 09:19:24 UTC  READINGS  places=20 letters=40 seen_sha256=4ed823f58676f67b17117b7c12674414e4ecfc7abcb8f25db2c5c3bd575fe233
2026-12-02 09:22:42 UTC  CROP  X01 X01_c01.jpg scan_box=526,724,616,817 size=677x700 on=G03
2026-12-02 09:26:09 UTC  APPLY  places=20 changed=6 page_sha256=bf6323599a0d7875e8f3a701768dcfa9d9035644ecefcf46b984248c69e502f3 answers_sha256=f5774770d2d13e512f9b9d9e235ed83ba6691319856129ab317d4394e7818c9f unknown_commands=0
2026-12-02 09:26:09 UTC  DONE  all conditions hold
2026-12-02 09:30:02 UTC  DONE  all conditions hold
2026-12-02 09:31:23 UTC  DONE  all conditions hold
2026-12-02 09:34:20 UTC  DONE  all conditions hold
```
