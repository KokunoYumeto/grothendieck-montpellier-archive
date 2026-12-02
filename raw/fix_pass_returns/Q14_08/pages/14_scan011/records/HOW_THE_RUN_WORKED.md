# How the run worked: Q14_08_14_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_08_14_011

Page: cote 14, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:16:03 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=17
2026-12-02 09:17:08 UTC  CROP  P02 P02_c01.jpg scan_box=1378,197,1444,242 size=700x477
2026-12-02 09:17:08 UTC  CROP  P03 P03_c01.jpg scan_box=577,293,741,355 size=700x265
2026-12-02 09:17:08 UTC  CROP  P04 P04_c01.jpg scan_box=1366,445,1701,590 size=700x303
2026-12-02 09:17:08 UTC  CROP  P05 P05_c01.jpg scan_box=742,783,843,880 size=700x672
2026-12-02 09:17:08 UTC  CROP  P06 P06_c01.jpg scan_box=1399,777,1509,852 size=700x477
2026-12-02 09:17:08 UTC  CROP  P07 P07_c01.jpg scan_box=1118,1031,1240,1125 size=700x539
2026-12-02 09:17:09 UTC  CROP  P08 P08_c01.jpg scan_box=899,1228,981,1296 size=700x580
2026-12-02 09:17:09 UTC  CROP  P09 P09_c01.jpg scan_box=751,1320,805,1389 size=548x700
2026-12-02 09:17:09 UTC  CROP  P11 P11_c01.jpg scan_box=794,1350,981,1424 size=700x277
2026-12-02 09:17:09 UTC  CROP  P12 P12_c01.jpg scan_box=1325,1619,1617,1682 size=700x151
2026-12-02 09:17:09 UTC  CROP  P13 P13_c01.jpg scan_box=1470,1684,1676,1749 size=700x221
2026-12-02 09:17:09 UTC  CROP  P14 P14_c01.jpg scan_box=389,1910,648,1975 size=700x176
2026-12-02 09:17:09 UTC  CROP  P15 P15_c01.jpg scan_box=950,1982,1031,2040 size=700x501
2026-12-02 09:17:10 UTC  CROP  P16 P16_c01.jpg scan_box=1117,1975,1189,2035 size=700x583
2026-12-02 09:17:10 UTC  CROP  P18 P18_c01.jpg scan_box=489,351,801,420 size=700x155 on=G01
2026-12-02 09:17:10 UTC  CROP  P18 P18_c02.jpg scan_box=505,383,965,474 size=700x138 on=G01
2026-12-02 09:17:10 UTC  CROP  P19 P19_c01.jpg scan_box=39,1029,471,1170 size=700x228 on=G03
2026-12-02 09:17:10 UTC  CROP  P19 P19_c02.jpg scan_box=14,1139,603,1260 size=700x144 on=G03
2026-12-02 09:17:10 UTC  CROP  P19 P19_c03.jpg scan_box=27,1223,628,1345 size=700x142 on=G03
2026-12-02 09:18:19 UTC  CROP  P03 P03_c02.jpg scan_box=749,316,832,352 size=700x304
2026-12-02 09:18:19 UTC  CROP  P19 P19_c04.jpg scan_box=209,1136,490,1207 size=700x177 on=G03
2026-12-02 09:19:10 UTC  READINGS  places=18 letters=36 seen_sha256=5488c01182d61932a0c6c8c117c1b2e195a5794894e9f886a72f7dc65fad0cf9
2026-12-02 09:21:14 UTC  CROP  X01 X01_c01.jpg scan_box=916,1611,1285,1689 size=700x148 on=G04
2026-12-02 09:23:53 UTC  APPLY  places=18 changed=4 page_sha256=af619825808bbeb5b2e7712ad9fc08769af27bd170d73418c6c6a2fddd80b35b answers_sha256=2ddb928944cf92636ec94bbf4fdd5002aef107ec57282047053cb76c4a1cd7bf unknown_commands=0
2026-12-02 09:23:54 UTC  DONE  all conditions hold
2026-12-02 09:49:05 UTC  APPLY  places=18 changed=4 page_sha256=af619825808bbeb5b2e7712ad9fc08769af27bd170d73418c6c6a2fddd80b35b answers_sha256=c6223df6fa17cffe6161d751d227738296dedc13e065b4499df9b1c950c5c256 unknown_commands=0
2026-12-02 09:49:05 UTC  DONE  all conditions hold
2026-12-02 09:54:57 UTC  DONE  all conditions hold
```
