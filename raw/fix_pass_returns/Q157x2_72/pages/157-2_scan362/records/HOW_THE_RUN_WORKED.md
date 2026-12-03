# How the run worked: Q157x2_72_157-2_362

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_72_157-2_362

Page: cote 157-2, scan 362. Written by tools/done.py from out/progress.log, 2026-12-03 16:50:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:43:43 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-03 16:44:44 UTC  CROP  P02 P02_c01.jpg scan_box=355,351,444,394 size=700x338
2026-12-03 16:44:44 UTC  CROP  P09 P09_c01.jpg scan_box=1189,1006,1278,1083 size=700x606 on=G03
2026-12-03 16:44:44 UTC  CROP  P11 P11_c01.jpg scan_box=554,1348,642,1466 size=522x700
2026-12-03 16:44:45 UTC  CROP  P12 P12_c01.jpg scan_box=633,1368,1037,1498 size=700x225
2026-12-03 16:44:45 UTC  CROP  P14 P14_c01.jpg scan_box=1424,1828,1538,1911 size=700x510
2026-12-03 16:44:45 UTC  CROP  P16 P16_c01.jpg scan_box=871,2038,1230,2177 size=700x271
2026-12-03 16:44:45 UTC  CROP  P17 P17_c01.jpg scan_box=276,2185,569,2271 size=700x205
2026-12-03 16:44:45 UTC  CROP  P18 P18_c01.jpg scan_box=626,2241,998,2342 size=700x190
2026-12-03 16:44:46 UTC  CROP  P18 P18_c02.jpg scan_box=1187,2203,1543,2313 size=700x216
2026-12-03 16:45:58 UTC  CROP  P16 P16_c02.jpg scan_box=1133,2033,1538,2146 size=700x195
2026-12-03 16:46:32 UTC  READINGS  places=8 letters=8 seen_sha256=4f7baffba7145f382305d94449219ec25c9517db8d305b1516219e11a2340633
2026-12-03 16:47:40 UTC  CROP  X01 X01_c01.jpg scan_box=966,321,1033,382 size=700x637 on=G01
2026-12-03 16:49:38 UTC  APPLY  places=8 changed=7 page_sha256=a121d138e103de0f7b24e070e49c57de3dd9fa1d8183449bcb9d6743568e111c answers_sha256=99a735007d4a2b9f276d9e25efd04fc3a8caf95a9332c4473f8da504e246c53e unknown_commands=0
2026-12-03 16:49:38 UTC  DONE  all conditions hold
2026-12-03 16:50:05 UTC  DONE  all conditions hold
```
