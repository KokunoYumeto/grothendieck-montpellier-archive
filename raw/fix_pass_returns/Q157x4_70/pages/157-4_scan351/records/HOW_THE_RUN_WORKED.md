# How the run worked: Q157x4_70_157-4_351

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_70_157-4_351

Page: cote 157-4, scan 351. Written by tools/done.py from out/progress.log, 2026-12-03 16:15:12 UTC.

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
| a letter | 1 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:09:57 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=15
2026-12-03 16:11:07 UTC  CROP  P01 P01_c01.jpg scan_box=611,1030,719,1103 size=700x473
2026-12-03 16:11:07 UTC  CROP  P02 P02_c01.jpg scan_box=530,1126,628,1238 size=612x700
2026-12-03 16:11:07 UTC  CROP  P08 P08_c01.jpg scan_box=1079,1526,1143,1603 size=582x700
2026-12-03 16:11:08 UTC  CROP  P10 P10_c01.jpg scan_box=1262,1583,1377,1656 size=700x444
2026-12-03 16:11:08 UTC  CROP  P10 P10_c02.jpg scan_box=892,1620,1383,1739 size=700x170
2026-12-03 16:11:08 UTC  CROP  P11 P11_c01.jpg scan_box=702,1831,1137,1945 size=700x183
2026-12-03 16:11:09 UTC  CROP  P14 P14_c01.jpg scan_box=740,2026,870,2147 size=700x652
2026-12-03 16:11:09 UTC  CROP  P04 P04_c01.jpg scan_box=1348,1191,1437,1284 size=670x700 on=G01
2026-12-03 16:12:44 UTC  READINGS  places=6 letters=6 seen_sha256=118d00fdfdaf2654d0a6cc74a964ab40100808169d60d6a6fbd8be25d5503141
2026-12-03 16:13:37 UTC  CROP  X01 X01_c01.jpg scan_box=453,1978,574,2066 size=700x509 on=G03
2026-12-03 16:15:12 UTC  APPLY  places=6 changed=6 page_sha256=79980e00679748586fbfae9b3f101acd2f48733b27cc38bd2b614b5866113b26 answers_sha256=2f5c505b562e0891dea8a79e62dabc7dc82c2f0ff516cc0d5106f447497921d6 unknown_commands=0
2026-12-03 16:15:12 UTC  DONE  all conditions hold
```
