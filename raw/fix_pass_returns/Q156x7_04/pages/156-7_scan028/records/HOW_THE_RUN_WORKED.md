# How the run worked: Q156x7_04_156-7_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_04_156-7_028

Page: cote 156-7, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 09:41:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| PLAIN | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 10 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:38:10 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=36
2026-12-03 09:39:04 UTC  CROP  P01 P01_c01.jpg scan_box=551,127,792,181 size=700x157
2026-12-03 09:39:05 UTC  CROP  P02 P02_c01.jpg scan_box=300,202,556,280 size=700x213
2026-12-03 09:39:05 UTC  CROP  P03 P03_c01.jpg scan_box=782,191,1154,423 size=700x437 on=page.jpg
2026-12-03 09:39:05 UTC  CROP  P04 P04_c01.jpg scan_box=729,389,799,443 size=700x540
2026-12-03 09:39:05 UTC  CROP  P07 P07_c01.jpg scan_box=573,519,822,601 size=700x231
2026-12-03 09:39:05 UTC  CROP  P09 P09_c01.jpg scan_box=285,756,641,847 size=700x179
2026-12-03 09:39:05 UTC  CROP  P11 P11_c01.jpg scan_box=1347,697,1598,772 size=700x209
2026-12-03 09:39:05 UTC  CROP  P16 P16_c01.jpg scan_box=700,931,1028,1221 size=700x619
2026-12-03 09:39:05 UTC  CROP  P16 P16_c02.jpg scan_box=745,1122,805,1186 size=656x700
2026-12-03 09:39:06 UTC  CROP  P20 P20_c01.jpg scan_box=303,1393,656,1483 size=700x178
2026-12-03 09:39:06 UTC  CROP  P22 P22_c01.jpg scan_box=853,1446,929,1524 size=682x700
2026-12-03 09:39:06 UTC  CROP  P24 P24_c01.jpg scan_box=735,1623,968,1700 size=700x231
2026-12-03 09:39:06 UTC  CROP  P28 P28_c01.jpg scan_box=327,1799,448,1869 size=700x405
2026-12-03 09:39:06 UTC  CROP  P30 P30_c01.jpg scan_box=924,1735,1272,1822 size=700x175
2026-12-03 09:39:06 UTC  CROP  P33 P33_c01.jpg scan_box=1244,1832,1377,1900 size=700x358
2026-12-03 09:39:06 UTC  CROP  P34 P34_c01.jpg scan_box=1118,1907,1254,1971 size=700x329
2026-12-03 09:39:07 UTC  CROP  P38 P38_c01.jpg scan_box=1133,2166,1227,2225 size=700x439
2026-12-03 09:39:47 UTC  READINGS  places=18 letters=35 seen_sha256=7dbef61a6a5b6dee6297e9337466ce266578670b5fa5376f19ffc39a5e892374
2026-12-03 09:40:30 UTC  CROP  P22 P22_c02.jpg scan_box=576,1474,821,1540 size=700x189
2026-12-03 09:40:30 UTC  CROP  P03 P03_c02.jpg scan_box=1034,322,1150,407 size=700x513 on=G02
2026-12-03 09:41:30 UTC  APPLY  places=18 changed=6 page_sha256=0118eaa42919347c6e9fd21d1e0fe627c906104885dcbe123a86122614039476 answers_sha256=8de79bb5a0c9f2ac20f227ed878aefed7058976bce7f115cd28f9568c8af673e unknown_commands=0
2026-12-03 09:41:30 UTC  DONE  all conditions hold
```
