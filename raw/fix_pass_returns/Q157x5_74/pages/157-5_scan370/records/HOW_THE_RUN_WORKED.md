# How the run worked: Q157x5_74_157-5_370

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_74_157-5_370

Page: cote 157-5, scan 370. Written by tools/done.py from out/progress.log, 2026-12-03 20:18:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:12:18 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=12
2026-12-03 20:12:41 UTC  CROP  P01 P01_c01.jpg scan_box=208,92,431,223 size=700x411
2026-12-03 20:12:41 UTC  CROP  P02 P02_c01.jpg scan_box=223,206,503,339 size=700x332
2026-12-03 20:12:41 UTC  CROP  P05 P05_c01.jpg scan_box=1245,864,1578,1059 size=700x410
2026-12-03 20:12:41 UTC  CROP  P05 P05_c02.jpg scan_box=235,1091,1072,1452 size=700x302
2026-12-03 20:12:41 UTC  CROP  P06 P06_c01.jpg scan_box=944,1249,1129,1361 size=700x424
2026-12-03 20:12:41 UTC  CROP  P07 P07_c01.jpg scan_box=1140,1202,1425,1345 size=700x351
2026-12-03 20:12:42 UTC  CROP  P11 P11_c01.jpg scan_box=838,1971,1385,2126 size=700x198
2026-12-03 20:12:56 UTC  READINGS  places=6 letters=6 seen_sha256=ed4527ddc5be1f6ba13c24fe605d4f7ea24d6ff8a92b5cc69b3106534f112b3c
2026-12-03 20:13:07 UTC  CROP  X01 X01_c01.jpg scan_box=775,1396,1136,1521 size=700x242 on=G03
2026-12-03 20:13:37 UTC  APPLY  places=6 changed=4 page_sha256=91fad1ccccbefaae840b2dba07436de3d8e6f7d33a4fff10f8dd76637f8dde5c answers_sha256=9176c75482e48dc0d181675ab5ef5b2a9325d8a9a83075af70815269168522fe unknown_commands=0
2026-12-03 20:13:37 UTC  DONE  all conditions hold
2026-12-03 20:18:41 UTC  DONE  all conditions hold
```
