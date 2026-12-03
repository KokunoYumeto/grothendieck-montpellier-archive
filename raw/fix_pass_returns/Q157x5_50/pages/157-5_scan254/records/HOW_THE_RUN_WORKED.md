# How the run worked: Q157x5_50_157-5_254

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_50_157-5_254

Page: cote 157-5, scan 254. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:38:58 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=36
2026-12-03 15:40:45 UTC  CROP  P02 P02_c01.jpg scan_box=451,123,932,217 size=700x137
2026-12-03 15:40:46 UTC  CROP  P02 P02_c02.jpg scan_box=921,110,1071,227 size=700x546
2026-12-03 15:40:47 UTC  CROP  P05 P05_c01.jpg scan_box=944,341,1049,428 size=700x580
2026-12-03 15:40:48 UTC  CROP  P06 P06_c01.jpg scan_box=640,388,827,499 size=700x416
2026-12-03 15:40:48 UTC  CROP  P14 P14_c01.jpg scan_box=459,1134,701,1245 size=700x321
2026-12-03 15:40:49 UTC  CROP  P16 P16_c01.jpg scan_box=289,1202,612,1325 size=700x267
2026-12-03 15:40:50 UTC  CROP  P18 P18_c01.jpg scan_box=628,1313,758,1409 size=700x517
2026-12-03 15:40:50 UTC  CROP  P23 P23_c01.jpg scan_box=1160,1452,1275,1579 size=634x700
2026-12-03 15:40:51 UTC  CROP  P25 P25_c01.jpg scan_box=1276,1577,1673,1686 size=700x192
2026-12-03 15:40:52 UTC  CROP  P26 P26_c01.jpg scan_box=853,1728,962,1813 size=700x546
2026-12-03 15:40:53 UTC  CROP  P30 P30_c01.jpg scan_box=495,2084,817,2185 size=700x220
2026-12-03 15:40:55 UTC  CROP  P32 P32_c01.jpg scan_box=412,2190,676,2322 size=700x350 on=page.jpg
2026-12-03 15:40:56 UTC  CROP  P34 P34_c01.jpg scan_box=1222,2131,1668,2258 size=700x199
2026-12-03 15:40:57 UTC  CROP  P37 P37_c01.jpg scan_box=64,1947,453,2340 size=693x700
2026-12-03 15:40:57 UTC  CROP  P37 P37_c02.jpg scan_box=662,1484,973,1765 size=700x632 on=G04
2026-12-03 15:43:13 UTC  READINGS  places=13 letters=13 seen_sha256=06eed8de5cd77229ada39e5cab211ea3d30bdeb068715819562b5c8e539191a0
2026-12-03 15:47:02 UTC  CROP  X01 X01_c01.jpg scan_box=1288,1350,1605,1477 size=700x280 on=G04
2026-12-03 15:50:01 UTC  APPLY  places=13 changed=13 page_sha256=1b7c8fa7105bbaae9586956971644f665462d6b17a4a4e6929c8c5b4b8ee6062 answers_sha256=b3932b8fded0a3f8b41523205658836a7bf810bb3ab87dfc7b86ced6a8895dd8 unknown_commands=0
2026-12-03 15:50:02 UTC  DONE  all conditions hold
2026-12-03 16:00:32 UTC  DONE  all conditions hold
```
