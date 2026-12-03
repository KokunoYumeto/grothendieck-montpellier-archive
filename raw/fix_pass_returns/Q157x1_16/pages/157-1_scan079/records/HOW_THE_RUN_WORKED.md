# How the run worked: Q157x1_16_157-1_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_16_157-1_079

Page: cote 157-1, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 17:09:52 UTC.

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
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| changed, without a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: P06 (none (G01 x0.62)), P07 (none (G01 x0.62)).

## The log

```
2026-12-03 17:06:11 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=25
2026-12-03 17:06:50 UTC  CROP  P02 P02_c01.jpg scan_box=1242,248,1440,343 size=700x336
2026-12-03 17:06:51 UTC  CROP  P04 P04_c01.jpg scan_box=445,426,903,550 size=700x190
2026-12-03 17:06:51 UTC  CROP  P15 P15_c01.jpg scan_box=532,1186,847,1337 size=700x336
2026-12-03 17:06:51 UTC  CROP  P15 P15_c02.jpg scan_box=850,1160,992,1277 size=700x577
2026-12-03 17:06:51 UTC  CROP  P15 P15_c03.jpg scan_box=520,1374,1026,1501 size=700x176
2026-12-03 17:06:51 UTC  CROP  P20 P20_c01.jpg scan_box=584,1755,1068,1901 size=700x211
2026-12-03 17:06:52 UTC  CROP  P20 P20_c02.jpg scan_box=594,1960,1070,2082 size=700x179
2026-12-03 17:06:52 UTC  CROP  P21 P21_c01.jpg scan_box=557,2079,666,2170 size=700x584 on=G04
2026-12-03 17:06:52 UTC  CROP  P23 P23_c01.jpg scan_box=1086,2055,1303,2151 size=700x310 on=G04
2026-12-03 17:07:43 UTC  READINGS  places=8 letters=8 seen_sha256=e1ef04c513cc902a7f4dac2d0b55d98819928ef50ed15fe734a14144dec77346
2026-12-03 17:08:32 UTC  CROP  P15 P15_c04.jpg scan_box=533,1403,657,1515 size=700x632 on=G02
2026-12-03 17:08:32 UTC  CROP  P20 P20_c03.jpg scan_box=757,1760,854,1838 size=700x563
2026-12-03 17:09:52 UTC  APPLY  places=8 changed=5 page_sha256=cbc815cdbda13dc209580718b2a9a41178e70493881b913c72c5658475d8763d answers_sha256=24110502c51e4773334ca325afed692f68d4448b9684f4bf59abf42fb775f7b1 unknown_commands=0
2026-12-03 17:09:52 UTC  DONE  all conditions hold
```
