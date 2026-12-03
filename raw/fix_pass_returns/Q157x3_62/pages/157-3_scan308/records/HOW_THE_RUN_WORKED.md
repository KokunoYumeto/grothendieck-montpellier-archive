# How the run worked: Q157x3_62_157-3_308

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_62_157-3_308

Page: cote 157-3, scan 308. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:58 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=27
2026-12-03 16:00:33 UTC  CROP  P01 P01_c01.jpg scan_box=724,90,1097,186 size=700x180
2026-12-03 16:00:34 UTC  CROP  P02 P02_c01.jpg scan_box=230,197,383,277 size=700x366
2026-12-03 16:00:34 UTC  CROP  P04 P04_c01.jpg scan_box=361,500,502,604 size=700x516
2026-12-03 16:00:34 UTC  CROP  P06 P06_c01.jpg scan_box=480,649,742,751 size=700x273
2026-12-03 16:00:34 UTC  CROP  P06 P06_c02.jpg scan_box=963,585,1253,714 size=700x311
2026-12-03 16:00:34 UTC  CROP  P06 P06_c03.jpg scan_box=1345,511,1651,725 size=700x490
2026-12-03 16:00:34 UTC  CROP  P08 P08_c01.jpg scan_box=651,800,950,900 size=700x234
2026-12-03 16:00:35 UTC  CROP  P11 P11_c01.jpg scan_box=1369,1023,1592,1092 size=700x217 on=G03
2026-12-03 16:00:35 UTC  CROP  P12 P12_c01.jpg scan_box=598,1168,1011,1317 size=700x253
2026-12-03 16:00:35 UTC  CROP  P12 P12_c02.jpg scan_box=830,1298,1045,1441 size=700x466
2026-12-03 16:00:35 UTC  CROP  P20 P20_c01.jpg scan_box=1210,1691,1567,1795 size=700x204
2026-12-03 16:00:35 UTC  CROP  P24 P24_c01.jpg scan_box=999,2108,1095,2204 size=700x700 on=G05
2026-12-03 16:00:36 UTC  CROP  P25 P25_c01.jpg scan_box=1170,2096,1303,2170 size=700x389 on=G05
2026-12-03 16:03:06 UTC  READINGS  places=10 letters=10 seen_sha256=1a0cb688a37d9be1dc80a50b5c448306de3fc926cbbff2ee50c8884a1b14f39c
2026-12-03 16:05:43 UTC  CROP  P12 P12_c03.jpg scan_box=1024,1163,1093,1228 size=700x659
2026-12-03 16:07:39 UTC  APPLY  places=10 changed=8 page_sha256=08862c9fc5ab4a5d43a3f32feb5e0e93e4f18bbc0c15dc41d1e2907f053e990b answers_sha256=85985b509e7af4de7182c9901b40534bd0d532db563a8d7cd940e978263031e2 unknown_commands=0
2026-12-03 16:07:39 UTC  DONE  all conditions hold
```
