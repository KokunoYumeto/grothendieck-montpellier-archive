# How the run worked: Q157x2_72_157-2_361

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_72_157-2_361

Page: cote 157-2, scan 361. Written by tools/done.py from out/progress.log, 2026-12-03 16:50:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:38:21 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=22
2026-12-03 16:39:35 UTC  CROP  P02 P02_c01.jpg scan_box=639,369,809,418 size=700x202
2026-12-03 16:39:35 UTC  CROP  P03 P03_c01.jpg scan_box=832,617,940,716 size=700x642
2026-12-03 16:39:35 UTC  CROP  P08 P08_c01.jpg scan_box=1507,1004,1666,1098 size=700x414
2026-12-03 16:39:35 UTC  CROP  P09 P09_c01.jpg scan_box=1110,1095,1307,1187 size=700x327
2026-12-03 16:39:36 UTC  CROP  P17 P17_c01.jpg scan_box=1004,1571,1077,1652 size=631x700
2026-12-03 16:39:36 UTC  CROP  P18 P18_c01.jpg scan_box=616,1703,731,1796 size=700x566 on=G03
2026-12-03 16:39:36 UTC  CROP  P19 P19_c01.jpg scan_box=1223,1714,1389,1808 size=700x396
2026-12-03 16:39:36 UTC  CROP  P21 P21_c01.jpg scan_box=683,2245,1066,2326 size=700x148
2026-12-03 16:39:36 UTC  CROP  P22 P22_c01.jpg scan_box=1173,2245,1370,2338 size=700x330
2026-12-03 16:39:36 UTC  CROP  X01 X01_c01.jpg scan_box=1344,1090,1549,1175 size=700x290 on=G02
2026-12-03 16:41:02 UTC  READINGS  places=9 letters=9 seen_sha256=1aa419fb9403b82c03d031b0ffd7902d9c9b40ab22a51dde4792b221cffd6438
2026-12-03 16:42:19 UTC  CROP  P09 P09_c02.jpg scan_box=1116,1102,1197,1169 size=700x579
2026-12-03 16:42:19 UTC  CROP  P09 P09_c03.jpg scan_box=1285,1018,1363,1083 size=700x583
2026-12-03 16:43:43 UTC  APPLY  places=9 changed=7 page_sha256=558e7f2ee5cc79329f2310b28cb98367c48d75871dc8428e67aa3c0c6e3286d9 answers_sha256=0505682db1cf8176d8a760e69c4d20920a272fa79a50d92a4dcc92574daeb5e5 unknown_commands=0
2026-12-03 16:43:43 UTC  DONE  all conditions hold
2026-12-03 16:49:37 UTC  DONE  all conditions hold
2026-12-03 16:50:05 UTC  DONE  all conditions hold
```
