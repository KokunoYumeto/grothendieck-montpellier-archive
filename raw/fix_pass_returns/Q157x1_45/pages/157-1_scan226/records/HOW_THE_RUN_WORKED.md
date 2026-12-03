# How the run worked: Q157x1_45_157-1_226

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_45_157-1_226

Page: cote 157-1, scan 226. Written by tools/done.py from out/progress.log, 2026-12-03 15:24:33 UTC.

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
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:19:44 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-03 15:20:53 UTC  CROP  P02 P02_c01.jpg scan_box=219,618,332,715 size=700x601 on=page.jpg
2026-12-03 15:20:53 UTC  CROP  P03 P03_c01.jpg scan_box=619,559,887,735 size=700x460 on=page.jpg
2026-12-03 15:20:54 UTC  CROP  P05 P05_c01.jpg scan_box=1393,977,1638,1112 size=700x386
2026-12-03 15:20:54 UTC  CROP  P06 P06_c01.jpg scan_box=928,1298,1102,1389 size=700x366
2026-12-03 15:20:54 UTC  CROP  P06 P06_c02.jpg scan_box=1028,1376,1161,1454 size=700x411
2026-12-03 15:20:55 UTC  CROP  P09 P09_c01.jpg scan_box=985,1545,1151,1622 size=700x325
2026-12-03 15:20:55 UTC  CROP  P10 P10_c01.jpg scan_box=645,1759,920,1945 size=700x473
2026-12-03 15:20:56 UTC  CROP  P10 P10_c02.jpg scan_box=1198,1708,1417,1831 size=700x393
2026-12-03 15:20:56 UTC  CROP  P11 P11_c01.jpg scan_box=1147,1899,1338,2006 size=700x392
2026-12-03 15:20:56 UTC  CROP  P12 P12_c01.jpg scan_box=1328,2025,1564,2142 size=700x347
2026-12-03 15:21:51 UTC  READINGS  places=8 letters=8 seen_sha256=459419baf34a72654831257e8c7b20197b4da8eac0bd20f15a8f55b87711b92a
2026-12-03 15:23:14 UTC  CROP  X01 X01_c01.jpg scan_box=1258,1511,1420,1592 size=700x350 on=G04
2026-12-03 15:24:32 UTC  APPLY  places=8 changed=8 page_sha256=bee80f618680790f1bb73557a4c4cedf810c0238acf08eaa7b83497cfa8ac063 answers_sha256=4a99e43e440867c493cd9fc72f368d989209965925e485e7f81b0dd0704c2f51 unknown_commands=0
2026-12-03 15:24:33 UTC  DONE  all conditions hold
```
