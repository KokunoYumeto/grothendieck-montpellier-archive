# How the run worked: Q157x4_40_157-4_199

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_40_157-4_199

Page: cote 157-4, scan 199. Written by tools/done.py from out/progress.log, 2026-12-03 15:40:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:35:50 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=17
2026-12-03 15:36:48 UTC  CROP  P01 P01_c01.jpg scan_box=942,323,1155,403 size=700x263
2026-12-03 15:36:49 UTC  CROP  P03 P03_c01.jpg scan_box=893,367,1184,447 size=700x192
2026-12-03 15:36:50 UTC  CROP  P04 P04_c01.jpg scan_box=368,684,745,800 size=700x215
2026-12-03 15:36:51 UTC  CROP  P05 P05_c01.jpg scan_box=1197,730,1368,791 size=700x250
2026-12-03 15:36:51 UTC  CROP  P06 P06_c01.jpg scan_box=779,832,1050,911 size=700x204
2026-12-03 15:36:52 UTC  CROP  P07 P07_c01.jpg scan_box=1041,860,1344,926 size=700x152
2026-12-03 15:36:52 UTC  CROP  P09 P09_c01.jpg scan_box=1089,1528,1219,1620 size=700x495
2026-12-03 15:36:53 UTC  CROP  P11 P11_c01.jpg scan_box=566,1880,890,1969 size=700x192 on=G04
2026-12-03 15:36:53 UTC  CROP  P13 P13_c01.jpg scan_box=757,1982,836,2053 size=700x629 on=G04
2026-12-03 15:36:54 UTC  CROP  P15 P15_c01.jpg scan_box=1435,1909,1661,2006 size=700x300 on=G04
2026-12-03 15:36:54 UTC  CROP  P17 P17_c01.jpg scan_box=1407,2201,1669,2304 size=700x275
2026-12-03 15:38:38 UTC  READINGS  places=11 letters=11 seen_sha256=96cca48611c5c6fc9b2f09f0d7ac1d9d1e524094f27b30bb9357119506639bb0
2026-12-03 15:40:48 UTC  APPLY  places=11 changed=11 page_sha256=d33801f29d4e225a3af1797c24e13b37ec84778210c01e782f032a31708a0746 answers_sha256=b997f0c97b9bee9d63c3d90fa0d2a9d120b51a7aab75c6d2781c9720d5a87069 unknown_commands=0
2026-12-03 15:40:48 UTC  DONE  all conditions hold
```
