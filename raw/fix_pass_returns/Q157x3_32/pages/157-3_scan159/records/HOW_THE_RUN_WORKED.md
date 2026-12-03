# How the run worked: Q157x3_32_157-3_159

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_32_157-3_159

Page: cote 157-3, scan 159. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 6 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 18 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:36:50 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=31
2026-12-03 15:38:31 UTC  CROP  P02 P02_c01.jpg scan_box=935,14,1255,121 size=700x234
2026-12-03 15:38:31 UTC  CROP  P03 P03_c01.jpg scan_box=1260,57,1459,150 size=700x327
2026-12-03 15:38:32 UTC  CROP  P04 P04_c01.jpg scan_box=547,113,888,201 size=700x181
2026-12-03 15:38:34 UTC  CROP  P06 P06_c01.jpg scan_box=574,328,683,394 size=700x424
2026-12-03 15:38:35 UTC  CROP  P08 P08_c01.jpg scan_box=952,313,1092,393 size=700x400
2026-12-03 15:38:36 UTC  CROP  P11 P11_c01.jpg scan_box=1158,526,1410,632 size=700x294
2026-12-03 15:38:36 UTC  CROP  P13 P13_c01.jpg scan_box=175,806,509,937 size=700x275
2026-12-03 15:38:37 UTC  CROP  P14 P14_c01.jpg scan_box=620,810,897,875 size=700x164
2026-12-03 15:38:38 UTC  CROP  P18 P18_c01.jpg scan_box=283,1191,764,1321 size=700x189
2026-12-03 15:38:39 UTC  CROP  P21 P21_c01.jpg scan_box=1411,1134,1656,1234 size=700x286
2026-12-03 15:38:39 UTC  CROP  P22 P22_c01.jpg scan_box=1355,1227,1555,1320 size=700x326
2026-12-03 15:38:40 UTC  CROP  P23 P23_c01.jpg scan_box=204,1438,490,1550 size=700x274 on=G04
2026-12-03 15:38:41 UTC  CROP  P26 P26_c01.jpg scan_box=733,1782,828,1852 size=700x516
2026-12-03 15:38:42 UTC  CROP  P28 P28_c01.jpg scan_box=720,1992,1054,2058 size=700x138
2026-12-03 15:38:42 UTC  CROP  P32 P32_c01.jpg scan_box=3,87,662,685 size=700x635 on=page.jpg
2026-12-03 15:38:43 UTC  CROP  P33 P33_c01.jpg scan_box=0,1131,686,1792 size=700x674 on=page.jpg
2026-12-03 15:38:44 UTC  CROP  P33 P33_c02.jpg scan_box=566,517,1224,1163 size=700x687 on=page.jpg
2026-12-03 15:40:10 UTC  CROP  P33 P33_c03.jpg scan_box=191,868,873,1545 size=700x695 on=page.jpg
2026-12-03 15:41:17 UTC  READINGS  places=16 letters=16 seen_sha256=50f75c04ed4619416fcaf61424b956b73168fc6036995a22e12a7055f2de1c02
2026-12-03 15:43:20 UTC  CROP  X01 X01_c01.jpg scan_box=1202,859,1482,955 size=700x240 on=G02
2026-12-03 15:43:21 UTC  CROP  X02 X02_c01.jpg scan_box=688,1082,930,1198 size=700x336 on=G03
2026-12-03 15:43:21 UTC  CROP  X03 X03_c01.jpg scan_box=1041,1831,1303,1936 size=700x281 on=G04
2026-12-03 15:43:22 UTC  CROP  X04 X04_c01.jpg scan_box=1279,1888,1589,2006 size=700x266 on=G05
2026-12-03 15:43:23 UTC  CROP  X05 X05_c01.jpg scan_box=804,1193,999,1274 size=700x291 on=G03
2026-12-03 15:48:05 UTC  APPLY  places=16 changed=18 page_sha256=af2a7e30b0a597c1c02956de19642ac79837113cd7415d8fabecd9d5c0013dcf answers_sha256=1a93ea97cae4a6162a5d3df58fcabf6f15eaa13f5a8cf2fbcaab030db58b283e unknown_commands=0
2026-12-03 15:48:05 UTC  DONE  all conditions hold
```
