# How the run worked: Q157x5_11_157-5_055

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_11_157-5_055

Page: cote 157-5, scan 55. Written by tools/done.py from out/progress.log, 2026-12-03 15:44:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 8 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:32 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=18
2026-12-03 15:41:14 UTC  CROP  P02 P02_c01.jpg scan_box=600,155,741,230 size=700x372
2026-12-03 15:41:14 UTC  CROP  P05 P05_c01.jpg scan_box=1250,195,1544,309 size=700x271
2026-12-03 15:41:15 UTC  CROP  P09 P09_c01.jpg scan_box=776,865,1281,991 size=700x175
2026-12-03 15:41:15 UTC  CROP  P10 P10_c01.jpg scan_box=301,1058,607,1164 size=700x242
2026-12-03 15:41:15 UTC  CROP  P11 P11_c01.jpg scan_box=1447,947,1582,1010 size=700x327
2026-12-03 15:41:15 UTC  CROP  P12 P12_c01.jpg scan_box=788,1174,903,1271 size=700x590
2026-12-03 15:41:16 UTC  CROP  P12 P12_c02.jpg scan_box=1000,1539,1185,1629 size=700x341
2026-12-03 15:41:16 UTC  CROP  P17 P17_c01.jpg scan_box=492,2112,722,2222 size=700x335
2026-12-03 15:41:16 UTC  CROP  P18 P18_c01.jpg scan_box=1267,2026,1460,2109 size=700x301
2026-12-03 15:42:31 UTC  CROP  P12 P12_c03.jpg scan_box=1361,1466,1669,1662 size=700x445 on=page.jpg
2026-12-03 15:42:47 UTC  READINGS  places=8 letters=8 seen_sha256=79f4c5f1c7125ba0c9cd2f038b431f63dedcfa7b1ec153c0275940d6a6b5a458
2026-12-03 15:44:21 UTC  APPLY  places=8 changed=8 page_sha256=cfebd6c84f7283608677b83123b0f8e0092eefd3f474a4c28e9b8ee63990241a answers_sha256=c542d970e80b44ab1a1b5e8c6e3427d1fb367c1e19e6f6528b695f717e58a9db unknown_commands=0
2026-12-03 15:44:21 UTC  DONE  all conditions hold
```
