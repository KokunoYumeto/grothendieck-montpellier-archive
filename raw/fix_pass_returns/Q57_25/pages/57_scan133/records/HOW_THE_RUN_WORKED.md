# How the run worked: Q57_25_57_133

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_25_57_133

Page: cote 57, scan 133. Written by tools/done.py from out/progress.log, 2026-12-03 15:01:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:54:48 UTC  PLACES  places=17 pictures=5 his=0 placed_by_map=23
2026-12-03 14:55:36 UTC  CROP  P02 P02_c01.jpg scan_box=685,135,934,261 size=700x354
2026-12-03 14:55:36 UTC  CROP  P03 P03_c01.jpg scan_box=924,395,1370,500 size=700x165
2026-12-03 14:55:36 UTC  CROP  P05 P05_c01.jpg scan_box=1246,525,1570,620 size=700x205
2026-12-03 14:55:36 UTC  CROP  P06 P06_c01.jpg scan_box=473,725,642,792 size=700x278
2026-12-03 14:55:37 UTC  CROP  P10 P10_c01.jpg scan_box=722,922,1141,1022 size=700x167
2026-12-03 14:55:37 UTC  CROP  P11 P11_c01.jpg scan_box=1556,949,1705,1032 size=700x390
2026-12-03 14:55:37 UTC  CROP  P12 P12_c01.jpg scan_box=284,1049,731,1144 size=700x149
2026-12-03 14:55:37 UTC  CROP  P13 P13_c01.jpg scan_box=323,1153,721,1249 size=700x169
2026-12-03 14:55:37 UTC  CROP  P13 P13_c02.jpg scan_box=721,1160,1036,1249 size=700x198
2026-12-03 14:55:38 UTC  CROP  P16 P16_c01.jpg scan_box=1005,1353,1336,1445 size=700x195
2026-12-03 14:55:38 UTC  CROP  P16 P16_c02.jpg scan_box=1385,1355,1691,1445 size=700x206
2026-12-03 14:55:38 UTC  CROP  P17 P17_c01.jpg scan_box=639,1661,984,1756 size=700x193
2026-12-03 14:55:38 UTC  CROP  P20 P20_c01.jpg scan_box=1387,1789,1654,1873 size=700x220
2026-12-03 14:55:38 UTC  CROP  P21 P21_c01.jpg scan_box=1540,1879,1678,1980 size=700x512
2026-12-03 14:55:39 UTC  CROP  P22 P22_c01.jpg scan_box=648,1958,1107,2042 size=700x128
2026-12-03 14:55:39 UTC  CROP  P22 P22_c02.jpg scan_box=688,2099,1121,2206 size=700x173
2026-12-03 14:55:39 UTC  CROP  P23 P23_c01.jpg scan_box=1155,1998,1376,2145 size=700x466
2026-12-03 14:56:59 UTC  READINGS  places=17 letters=33 seen_sha256=aade21982f60dffa846f0ccb948b778ec6b7ea6424006c15f969b4143095fc1e
2026-12-03 14:59:19 UTC  CROP  P22 P22_c03.jpg scan_box=720,2037,1134,2123 size=700x145
2026-12-03 14:59:19 UTC  CROP  P11 P11_c02.jpg scan_box=1185,1810,1400,1884 size=700x241 on=G04
2026-12-03 14:59:19 UTC  CROP  P20 P20_c02.jpg scan_box=1410,1810,1625,1855 size=700x147
2026-12-03 15:01:43 UTC  APPLY  places=17 changed=13 page_sha256=67c3cceeac3c3ec2a48437661893888d1c7ac390b923ffa00976fb74e76cb3d2 answers_sha256=15e8253508335dd7ce97d5a0c38502b1fbf8ad08835b2ad202c729587874c76f unknown_commands=0
2026-12-03 15:01:43 UTC  DONE  all conditions hold
```
