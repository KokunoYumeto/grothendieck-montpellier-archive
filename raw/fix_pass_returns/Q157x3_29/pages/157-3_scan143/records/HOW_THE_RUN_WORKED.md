# How the run worked: Q157x3_29_157-3_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_29_157-3_143

Page: cote 157-3, scan 143. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:09:16 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=24
2026-12-03 20:09:29 UTC  CROP  P02 P02_c01.jpg scan_box=563,181,881,330 size=700x328
2026-12-03 20:09:29 UTC  CROP  P02 P02_c02.jpg scan_box=885,206,1104,322 size=700x371
2026-12-03 20:09:29 UTC  CROP  P03 P03_c01.jpg scan_box=584,457,790,563 size=700x360
2026-12-03 20:09:29 UTC  CROP  P04 P04_c01.jpg scan_box=1119,311,1569,505 size=700x302
2026-12-03 20:09:29 UTC  CROP  P05 P05_c01.jpg scan_box=1447,419,1529,502 size=692x700
2026-12-03 20:09:29 UTC  CROP  P07 P07_c01.jpg scan_box=1474,510,1613,628 size=700x594
2026-12-03 20:09:29 UTC  CROP  P13 P13_c01.jpg scan_box=427,925,822,1035 size=700x195
2026-12-03 20:09:29 UTC  CROP  P15 P15_c01.jpg scan_box=239,1245,596,1370 size=700x245
2026-12-03 20:09:30 UTC  CROP  P16 P16_c01.jpg scan_box=1130,1202,1498,1306 size=700x198
2026-12-03 20:09:30 UTC  CROP  P18 P18_c01.jpg scan_box=937,1304,1458,1409 size=700x141
2026-12-03 20:09:30 UTC  CROP  P23 P23_c01.jpg scan_box=572,2144,1044,2340 size=700x291
2026-12-03 20:09:30 UTC  CROP  P24 P24_c01.jpg scan_box=191,2238,560,2324 size=700x163
2026-12-03 20:09:48 UTC  READINGS  places=11 letters=11 seen_sha256=6b625d9da145ad46668d3544ab0177fd016f83f881d5f000e318ff325163b94c
2026-12-03 20:09:51 UTC  CROP  P13 P13_c02.jpg scan_box=823,900,1124,1004 size=700x242
2026-12-03 20:09:51 UTC  CROP  P16 P16_c02.jpg scan_box=1277,1211,1547,1320 size=700x283
2026-12-03 20:10:53 UTC  APPLY  places=11 changed=6 page_sha256=f26672f925befcbd6744f9836242e613136ba86a63d7ebdd3cd0ccb6972ba627 answers_sha256=e19e7a7513a96e5b79350ac17c6f081e11e413159ef684f25314bb3cde119feb unknown_commands=0
2026-12-03 20:10:53 UTC  DONE  all conditions hold
2026-12-03 20:14:28 UTC  DONE  all conditions hold
```
