# How the run worked: Q157x5_61_157-5_305

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_61_157-5_305

Page: cote 157-5, scan 305. Written by tools/done.py from out/progress.log, 2026-12-03 15:03:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:57:57 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=20
2026-12-03 14:59:04 UTC  CROP  P01 P01_c01.jpg scan_box=711,116,818,172 size=700x366
2026-12-03 14:59:04 UTC  CROP  P03 P03_c01.jpg scan_box=559,176,759,253 size=700x270
2026-12-03 14:59:05 UTC  CROP  P11 P11_c01.jpg scan_box=365,948,602,1017 size=700x204
2026-12-03 14:59:05 UTC  CROP  P13 P13_c01.jpg scan_box=1102,1171,1407,1234 size=700x145
2026-12-03 14:59:05 UTC  CROP  P14 P14_c01.jpg scan_box=1157,1264,1270,1348 size=700x520
2026-12-03 14:59:05 UTC  CROP  P14 P14_c02.jpg scan_box=244,1312,417,1391 size=700x320
2026-12-03 14:59:05 UTC  CROP  P17 P17_c01.jpg scan_box=1397,1661,1668,1746 size=700x220
2026-12-03 14:59:06 UTC  CROP  P20 P20_c01.jpg scan_box=881,2105,969,2172 size=700x533
2026-12-03 14:59:06 UTC  CROP  P21 P21_c01.jpg scan_box=26,846,273,1167 size=539x700 on=G02
2026-12-03 15:00:00 UTC  READINGS  places=8 letters=8 seen_sha256=391b28447bf7913d763f5237cae907869c10d4e99f6a6dd5a77aa30dd1f99c3f
2026-12-03 15:01:21 UTC  CROP  P11 P11_c02.jpg scan_box=525,915,671,1010 size=700x455
2026-12-03 15:01:21 UTC  CROP  X01 X01_c01.jpg scan_box=1445,2138,1589,2308 size=593x700 on=G05
2026-12-03 15:03:50 UTC  APPLY  places=8 changed=8 page_sha256=86f01aae119ecd3b51657a00798bcc9f3dc4a4722fbd96cd8c526554761a64bb answers_sha256=f027631e572a1c537234a9c12be26a4191008a0daffd61969804b22ba48bf717 unknown_commands=0
2026-12-03 15:03:51 UTC  DONE  all conditions hold
```
