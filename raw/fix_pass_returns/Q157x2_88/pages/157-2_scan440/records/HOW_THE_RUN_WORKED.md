# How the run worked: Q157x2_88_157-2_440

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_88_157-2_440

Page: cote 157-2, scan 440. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 15 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:58 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=23
2026-12-03 15:31:02 UTC  CROP  P01 P01_c01.jpg scan_box=235,161,351,219 size=700x350
2026-12-03 15:31:02 UTC  CROP  P02 P02_c01.jpg scan_box=666,207,888,271 size=700x202
2026-12-03 15:31:03 UTC  CROP  P03 P03_c01.jpg scan_box=1452,147,1656,283 size=700x467
2026-12-03 15:31:03 UTC  CROP  P04 P04_c01.jpg scan_box=244,308,294,377 size=507x700
2026-12-03 15:31:03 UTC  CROP  P06 P06_c01.jpg scan_box=979,372,1145,449 size=700x325
2026-12-03 15:31:04 UTC  CROP  P08 P08_c01.jpg scan_box=1079,441,1354,546 size=700x267
2026-12-03 15:31:04 UTC  CROP  P10 P10_c01.jpg scan_box=1152,554,1330,623 size=700x271
2026-12-03 15:31:05 UTC  CROP  P11 P11_c01.jpg scan_box=249,710,433,780 size=700x266
2026-12-03 15:31:05 UTC  CROP  P12 P12_c01.jpg scan_box=918,636,1005,710 size=700x595
2026-12-03 15:31:05 UTC  CROP  P13 P13_c01.jpg scan_box=540,1050,625,1170 size=496x700
2026-12-03 15:31:05 UTC  CROP  P14 P14_c01.jpg scan_box=489,1101,1115,1264 size=700x182
2026-12-03 15:31:06 UTC  CROP  P15 P15_c01.jpg scan_box=1082,1178,1377,1292 size=700x271
2026-12-03 15:31:06 UTC  CROP  P16 P16_c01.jpg scan_box=326,1386,584,1498 size=700x304
2026-12-03 15:31:06 UTC  CROP  P17 P17_c01.jpg scan_box=1096,1351,1661,1520 size=700x209
2026-12-03 15:31:06 UTC  CROP  P22 P22_c01.jpg scan_box=447,2101,637,2194 size=700x343
2026-12-03 15:31:07 UTC  CROP  P23 P23_c01.jpg scan_box=248,2161,879,2342 size=700x201
2026-12-03 15:31:07 UTC  CROP  P23 P23_c02.jpg scan_box=855,2112,1610,2334 size=700x206
2026-12-03 15:31:07 UTC  CROP  P24 P24_c01.jpg scan_box=3,1199,355,1615 size=592x700
2026-12-03 15:31:08 UTC  CROP  P24 P24_c02.jpg scan_box=3,1518,379,1941 size=622x700
2026-12-03 15:34:12 UTC  READINGS  places=17 letters=17 seen_sha256=9894ddc5ea6ddd1c9db102d2fa4cbd5ba4d97e672aa4f99bd58777fe0294459d
2026-12-03 15:36:31 UTC  CROP  P17 P17_c02.jpg scan_box=962,1428,1104,1513 size=700x419
2026-12-03 15:36:32 UTC  CROP  P08 P08_c02.jpg scan_box=1081,449,1187,532 size=700x548
2026-12-03 15:37:55 UTC  APPLY  places=17 changed=15 page_sha256=ae7d890d0522a4157591415ed386cbadf71bf2a3d73eb1cb5ba4c2de88919971 answers_sha256=173ecdcc0d4af82decc88438da18479fa8fb404d5fec4f8dfc8efafbf339d0fa unknown_commands=0
2026-12-03 15:37:55 UTC  DONE  all conditions hold
2026-12-03 15:53:02 UTC  DONE  all conditions hold
```
