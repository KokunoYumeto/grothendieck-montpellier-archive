# How the run worked: Q12s_06_12_090

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_06_12_090

Page: cote 12, scan 90. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 12 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:48:55 UTC  PLACES  places=16 pictures=4 his=0 placed_by_map=23
2026-12-02 15:50:01 UTC  CROP  P01 P01_c01.jpg scan_box=877,18,1190,88 size=700x157
2026-12-02 15:50:01 UTC  CROP  P03 P03_c01.jpg scan_box=206,201,366,272 size=700x311
2026-12-02 15:50:02 UTC  CROP  P05 P05_c01.jpg scan_box=805,275,1022,362 size=700x281
2026-12-02 15:50:02 UTC  CROP  P07 P07_c01.jpg scan_box=1202,268,1360,347 size=700x350
2026-12-02 15:50:02 UTC  CROP  P08 P08_c01.jpg scan_box=228,484,423,574 size=700x323
2026-12-02 15:50:02 UTC  CROP  P10 P10_c01.jpg scan_box=875,471,1194,567 size=700x211
2026-12-02 15:50:02 UTC  CROP  P11 P11_c01.jpg scan_box=1334,458,1459,535 size=700x431
2026-12-02 15:50:02 UTC  CROP  P12 P12_c01.jpg scan_box=472,711,775,812 size=700x233
2026-12-02 15:50:03 UTC  CROP  P14 P14_c01.jpg scan_box=1420,677,1666,759 size=700x233
2026-12-02 15:50:03 UTC  CROP  P15 P15_c01.jpg scan_box=1367,775,1544,861 size=700x340
2026-12-02 15:50:03 UTC  CROP  P18 P18_c01.jpg scan_box=890,1134,961,1199 size=700x641
2026-12-02 15:50:03 UTC  CROP  P19 P19_c01.jpg scan_box=1168,1196,1278,1288 size=700x585
2026-12-02 15:50:03 UTC  CROP  P20 P20_c01.jpg scan_box=1440,1220,1501,1282 size=689x700
2026-12-02 15:50:03 UTC  CROP  P22 P22_c01.jpg scan_box=1414,1995,1493,2060 size=700x576
2026-12-02 15:50:04 UTC  CROP  P23 P23_c01.jpg scan_box=1574,1998,1618,2067 size=446x700
2026-12-02 15:50:04 UTC  CROP  P24 P24_c01.jpg scan_box=22,1333,312,1535 size=700x488 on=page.jpg
2026-12-02 15:52:05 UTC  READINGS  places=16 letters=17 seen_sha256=ef18abb3bed389f62026419533fab55e00a2968476c32565e15b0c03880c0138
2026-12-02 15:52:36 UTC  CROP  P03 P03_c02.jpg scan_box=1290,183,1624,272 size=700x187 on=G01
2026-12-02 15:52:36 UTC  CROP  X01 X01_c01.jpg scan_box=1211,571,1548,655 size=700x174 on=G02
2026-12-02 15:56:11 UTC  APPLY  places=16 changed=14 page_sha256=fc4ed791b68909baf68d72a6ba8b452c95a83cefdd683172c17aaf62a59084c7 answers_sha256=7a83e426e02508ffea4c60c4252f651b96050ba9767a249034737a67fa402e93 unknown_commands=0
2026-12-02 15:56:11 UTC  DONE  all conditions hold
```
