# How the run worked: Q157x5_45_157-5_228

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_45_157-5_228

Page: cote 157-5, scan 228. Written by tools/done.py from out/progress.log, 2026-12-03 16:05:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:40 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=24
2026-12-03 15:38:45 UTC  CROP  P05 P05_c01.jpg scan_box=1022,257,1186,362 size=700x448
2026-12-03 15:38:45 UTC  CROP  P09 P09_c01.jpg scan_box=1179,713,1644,871 size=700x238 on=G02
2026-12-03 15:38:46 UTC  CROP  P10 P10_c01.jpg scan_box=1267,850,1360,962 size=581x700
2026-12-03 15:38:46 UTC  CROP  P14 P14_c01.jpg scan_box=439,1059,1067,1196 size=700x153
2026-12-03 15:38:46 UTC  CROP  P16 P16_c01.jpg scan_box=265,1245,1211,1431 size=700x138
2026-12-03 15:38:47 UTC  CROP  P17 P17_c01.jpg scan_box=608,1399,685,1471 size=700x655 on=G03
2026-12-03 15:38:47 UTC  CROP  P18 P18_c01.jpg scan_box=290,1494,520,1604 size=700x335 on=G03
2026-12-03 15:38:48 UTC  CROP  P19 P19_c01.jpg scan_box=533,1413,1012,1530 size=700x171 on=G03
2026-12-03 15:38:48 UTC  CROP  P24 P24_c01.jpg scan_box=566,2012,1080,2182 size=700x232
2026-12-03 15:38:48 UTC  CROP  P24 P24_c02.jpg scan_box=1056,1938,1651,2245 size=700x361
2026-12-03 15:38:49 UTC  CROP  P24 P24_c03.jpg scan_box=619,2186,1234,2336 size=700x171
2026-12-03 15:38:49 UTC  CROP  X01 X01_c01.jpg scan_box=1028,1590,1188,1662 size=700x315 on=G03
2026-12-03 15:40:47 UTC  READINGS  places=9 letters=9 seen_sha256=b7982361d77db011909948dab16114edd0b403f57d8ac25f307a4d489c9f56f2
2026-12-03 15:43:06 UTC  CROP  X02 X02_c01.jpg scan_box=1013,605,1157,681 size=700x369 on=G01
2026-12-03 15:43:06 UTC  CROP  X03 X03_c01.jpg scan_box=758,966,919,1067 size=700x439 on=G02
2026-12-03 15:43:06 UTC  CROP  P01 P01_c01.jpg scan_box=877,102,1100,194 size=700x289 on=G01
2026-12-03 15:46:17 UTC  APPLY  places=9 changed=11 page_sha256=bfd2a45cb8a2786a017ce6d66473fe922c564160341ebfd661828a0058c69582 answers_sha256=ae1b31e9cf6fbb8bc9a0a912214570eb34875e39de554b7a448a4b7b6024cf82 unknown_commands=0
2026-12-03 15:46:18 UTC  DONE  all conditions hold
2026-12-03 15:58:09 UTC  APPLY  places=9 changed=11 page_sha256=bfd2a45cb8a2786a017ce6d66473fe922c564160341ebfd661828a0058c69582 answers_sha256=c8429e64b7f6b7adb4c956db2fb9af0c629a7eafd6a2d1600def55d24fcbb138 unknown_commands=0
2026-12-03 15:58:09 UTC  DONE  all conditions hold
2026-12-03 16:05:10 UTC  DONE  all conditions hold
```
