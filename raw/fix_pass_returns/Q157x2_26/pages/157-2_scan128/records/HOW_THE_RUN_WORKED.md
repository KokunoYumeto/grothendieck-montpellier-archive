# How the run worked: Q157x2_26_157-2_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_26_157-2_128

Page: cote 157-2, scan 128. Written by tools/done.py from out/progress.log, 2026-12-03 15:42:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:37:43 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=20
2026-12-03 15:38:55 UTC  CROP  P01 P01_c01.jpg scan_box=412,269,673,373 size=700x279
2026-12-03 15:38:56 UTC  CROP  P02 P02_c01.jpg scan_box=423,530,724,630 size=700x233
2026-12-03 15:38:57 UTC  CROP  P03 P03_c01.jpg scan_box=1074,614,1380,708 size=700x215
2026-12-03 15:38:57 UTC  CROP  P07 P07_c01.jpg scan_box=923,914,1155,1014 size=700x302
2026-12-03 15:38:58 UTC  CROP  P08 P08_c01.jpg scan_box=1306,880,1445,971 size=700x458
2026-12-03 15:38:59 UTC  CROP  P16 P16_c01.jpg scan_box=400,1708,565,1801 size=700x395
2026-12-03 15:39:00 UTC  CROP  P17 P17_c01.jpg scan_box=583,1758,1014,1860 size=700x166 on=G04
2026-12-03 15:39:01 UTC  CROP  P18 P18_c01.jpg scan_box=906,1925,1044,1996 size=700x360
2026-12-03 15:39:38 UTC  READINGS  places=8 letters=8 seen_sha256=76c93649b26dfe679d86c5cc660519b3180ff7c1e154da71e9d7f144a90933a1
2026-12-03 15:40:18 UTC  CROP  P17 P17_c02.jpg scan_box=742,1789,787,1851 size=508x700 on=G04
2026-12-03 15:40:18 UTC  CROP  P07 P07_c02.jpg scan_box=1021,878,1261,1001 size=700x359
2026-12-03 15:42:37 UTC  APPLY  places=8 changed=4 page_sha256=9d5b9eb1fb1b278a4e3d7efa94ae20340e964718a4fede223c205d39c7cbec33 answers_sha256=5999af7e1cb6c8723b2e4cc20e1e7010a6a71fa341a8aeb50fce8a1249522988 unknown_commands=0
2026-12-03 15:42:37 UTC  DONE  all conditions hold
```
