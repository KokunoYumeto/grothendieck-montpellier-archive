# How the run worked: Q64_14_64_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_14_64_020

Page: cote 64, scan 20. Written by tools/done.py from out/progress.log, 2026-12-03 15:49:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:51 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=8
2026-12-03 15:33:36 UTC  CROP  P01 P01_c01.jpg scan_box=450,306,569,391 size=700x500
2026-12-03 15:33:36 UTC  CROP  P01 P01_c02.jpg scan_box=732,157,864,244 size=700x461
2026-12-03 15:33:36 UTC  CROP  P02 P02_c01.jpg scan_box=301,1234,685,1331 size=700x177
2026-12-03 15:33:36 UTC  CROP  P03 P03_c01.jpg scan_box=961,1177,1032,1274 size=512x700
2026-12-03 15:33:36 UTC  CROP  P04 P04_c01.jpg scan_box=1307,1183,1603,1271 size=700x208
2026-12-03 15:33:37 UTC  CROP  P05 P05_c01.jpg scan_box=673,1288,934,1402 size=700x306
2026-12-03 15:33:37 UTC  CROP  P08 P08_c01.jpg scan_box=519,1776,690,2126 size=342x700
2026-12-03 15:33:37 UTC  CROP  P08 P08_c02.jpg scan_box=900,1772,1131,2112 size=476x700
2026-12-03 15:33:38 UTC  CROP  P09 P09_c01.jpg scan_box=23,1321,364,1625 size=700x624 on=page.jpg
2026-12-03 15:33:38 UTC  CROP  P08 P08_c03.jpg scan_box=82,1699,509,1809 size=700x180
2026-12-03 15:33:38 UTC  CROP  P01 P01_c03.jpg scan_box=405,649,578,766 size=700x473
2026-12-03 15:35:24 UTC  CROP  X01 X01_c01.jpg scan_box=22,1762,523,1931 size=700x236 on=M01
2026-12-03 15:35:25 UTC  CROP  P11 P11_c01.jpg scan_box=668,1771,1126,1924 size=700x234 on=M02
2026-12-03 15:35:25 UTC  CROP  X02 X02_c01.jpg scan_box=120,1861,500,1987 size=700x232 on=M01
2026-12-03 15:36:48 UTC  READINGS  places=7 letters=12 seen_sha256=d144f29b643a6b3598b3994123c0d5496c2ecdf006a01f0c4f6b213a94b70b40
2026-12-03 15:39:54 UTC  APPLY  places=7 changed=5 page_sha256=cfd74ce392b9140a90ae10792eec6647750cdbd49a8359cfbbe9dd57c4c4b85d answers_sha256=0d27a39f728fc77e62fef27577380027165afd561a6c2defc30257bbb024b808 unknown_commands=0
2026-12-03 15:39:54 UTC  DONE  all conditions hold
2026-12-03 15:49:52 UTC  DONE  all conditions hold
```
