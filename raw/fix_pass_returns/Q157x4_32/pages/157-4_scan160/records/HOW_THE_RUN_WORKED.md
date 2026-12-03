# How the run worked: Q157x4_32_157-4_160

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_32_157-4_160

Page: cote 157-4, scan 160. Written by tools/done.py from out/progress.log, 2026-12-03 18:54:43 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:49:42 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=18
2026-12-03 18:50:36 UTC  CROP  P01 P01_c01.jpg scan_box=624,201,773,310 size=700x512
2026-12-03 18:50:37 UTC  CROP  P01 P01_c02.jpg scan_box=781,303,854,363 size=700x575
2026-12-03 18:50:37 UTC  CROP  P03 P03_c01.jpg scan_box=624,422,1104,536 size=700x166
2026-12-03 18:50:37 UTC  CROP  P09 P09_c01.jpg scan_box=275,1060,364,1140 size=700x629
2026-12-03 18:50:37 UTC  CROP  P09 P09_c02.jpg scan_box=768,1023,917,1111 size=700x413
2026-12-03 18:50:37 UTC  CROP  P11 P11_c01.jpg scan_box=348,1360,458,1441 size=700x515
2026-12-03 18:50:37 UTC  CROP  P16 P16_c01.jpg scan_box=685,1993,812,2086 size=700x513
2026-12-03 18:50:38 UTC  CROP  P17 P17_c01.jpg scan_box=1207,2113,1329,2172 size=700x339
2026-12-03 18:51:45 UTC  READINGS  places=6 letters=6 seen_sha256=7b81f20bbcea271cbf010c35276b4caec9138dde8812afa1cce41f7e98651830
2026-12-03 18:53:01 UTC  CROP  P01 P01_c03.jpg scan_box=699,117,831,186 size=700x366
2026-12-03 18:54:43 UTC  APPLY  places=6 changed=5 page_sha256=e0230bc204be78be9f471c6c49bceed4e6f7b19035b1fee458d21d501ffb8da2 answers_sha256=a9c7045c44ebbfaa425522793f7982c21636b4e925f657a08d4f0c3ba48e5f8e unknown_commands=0
2026-12-03 18:54:43 UTC  DONE  all conditions hold
```
