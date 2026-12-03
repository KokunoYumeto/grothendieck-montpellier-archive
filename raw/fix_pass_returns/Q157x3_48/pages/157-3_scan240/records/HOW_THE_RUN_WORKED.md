# How the run worked: Q157x3_48_157-3_240

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_48_157-3_240

Page: cote 157-3, scan 240. Written by tools/done.py from out/progress.log, 2026-12-03 20:13:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:58 UTC  PLACES  places=8 pictures=2 his=0 placed_by_map=16
2026-12-03 20:11:08 UTC  CROP  P01 P01_c01.jpg scan_box=283,120,694,293 size=700x295
2026-12-03 20:11:08 UTC  CROP  P01 P01_c02.jpg scan_box=690,122,981,287 size=700x397
2026-12-03 20:11:08 UTC  CROP  P01 P01_c03.jpg scan_box=969,116,1339,225 size=700x206
2026-12-03 20:11:09 UTC  CROP  P01 P01_c04.jpg scan_box=1314,124,1676,288 size=700x317
2026-12-03 20:11:09 UTC  CROP  P03 P03_c01.jpg scan_box=679,648,1112,767 size=700x192
2026-12-03 20:11:09 UTC  CROP  P04 P04_c01.jpg scan_box=313,912,669,1030 size=700x232
2026-12-03 20:11:10 UTC  CROP  P07 P07_c01.jpg scan_box=309,1169,451,1271 size=700x503
2026-12-03 20:11:10 UTC  CROP  P08 P08_c01.jpg scan_box=932,1086,1078,1208 size=700x585
2026-12-03 20:11:11 UTC  CROP  P10 P10_c01.jpg scan_box=1485,1045,1673,1169 size=700x462
2026-12-03 20:11:11 UTC  CROP  P12 P12_c01.jpg scan_box=1288,1243,1447,1343 size=700x440
2026-12-03 20:11:11 UTC  CROP  P14 P14_c01.jpg scan_box=601,1381,960,1496 size=700x224
2026-12-03 20:11:26 UTC  READINGS  places=8 letters=8 seen_sha256=6f04ca43a1c9cc03dd364957f2c8b44fe767d8f81b64e673a64d9fbb899f7bf5
2026-12-03 20:12:00 UTC  APPLY  places=8 changed=6 page_sha256=b3bd842fd7227dc43dcda53b068cfe7dcef9046abe8c813b3a3267a08fcbf8a5 answers_sha256=f5481f4c9bcd15e94491efdc80313a6d51caa68232e62458221ac36b530ed898 unknown_commands=0
2026-12-03 20:12:00 UTC  DONE  all conditions hold
2026-12-03 20:13:36 UTC  DONE  all conditions hold
```
