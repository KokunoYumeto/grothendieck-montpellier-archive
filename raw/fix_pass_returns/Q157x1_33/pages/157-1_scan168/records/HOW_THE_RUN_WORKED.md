# How the run worked: Q157x1_33_157-1_168

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_33_157-1_168

Page: cote 157-1, scan 168. Written by tools/done.py from out/progress.log, 2026-12-03 15:25:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:23:18 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=14
2026-12-03 15:24:07 UTC  CROP  P01 P01_c01.jpg scan_box=872,53,1017,129 size=700x367
2026-12-03 15:24:07 UTC  CROP  P02 P02_c01.jpg scan_box=1009,53,1173,138 size=700x363
2026-12-03 15:24:07 UTC  CROP  P03 P03_c01.jpg scan_box=1431,127,1582,199 size=700x334
2026-12-03 15:24:08 UTC  CROP  P05 P05_c01.jpg scan_box=621,301,713,382 size=700x616
2026-12-03 15:24:08 UTC  CROP  P10 P10_c01.jpg scan_box=1031,861,1640,1059 size=700x228
2026-12-03 15:24:08 UTC  CROP  P11 P11_c01.jpg scan_box=240,1113,539,1223 size=700x258
2026-12-03 15:24:08 UTC  CROP  P15 P15_c01.jpg scan_box=298,2146,446,2338 size=540x700 on=page.jpg
2026-12-03 15:24:09 UTC  CROP  P15 P15_c02.jpg scan_box=1112,974,1618,1329 size=700x491 on=G03
2026-12-03 15:24:26 UTC  READINGS  places=7 letters=7 seen_sha256=a4421d1387a5671cb3cb596eac17ff700eb07935a62f963ed5f624fecb6c4da7
2026-12-03 15:25:17 UTC  CROP  X01 X01_c01.jpg scan_box=346,596,433,652 size=700x451 on=G01
2026-12-03 15:25:18 UTC  CROP  X02 X02_c01.jpg scan_box=756,1055,832,1109 size=700x497 on=G02
2026-12-03 15:25:52 UTC  APPLY  places=7 changed=7 page_sha256=53a814aab3da44123d971731102beb2a71f2bcb296826abadf9085239099fb4e answers_sha256=d010d4ab1ae7d81870dfac1361833a614b4b1a746263d23400baefe74500d2f1 unknown_commands=0
2026-12-03 15:25:53 UTC  DONE  all conditions hold
```
