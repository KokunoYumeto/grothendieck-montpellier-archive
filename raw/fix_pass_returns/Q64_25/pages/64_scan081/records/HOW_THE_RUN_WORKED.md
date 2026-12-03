# How the run worked: Q64_25_64_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_25_64_081

Page: cote 64, scan 81. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:53 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=15
2026-12-03 15:32:52 UTC  CROP  P01 P01_c01.jpg scan_box=1038,95,1168,172 size=700x415
2026-12-03 15:32:52 UTC  CROP  P03 P03_c01.jpg scan_box=509,301,740,429 size=700x388
2026-12-03 15:32:52 UTC  CROP  P03 P03_c02.jpg scan_box=825,310,1120,427 size=700x278
2026-12-03 15:32:52 UTC  CROP  P05 P05_c01.jpg scan_box=952,522,1104,597 size=700x345
2026-12-03 15:32:53 UTC  CROP  P08 P08_c01.jpg scan_box=537,767,709,924 size=700x639
2026-12-03 15:32:53 UTC  CROP  P08 P08_c02.jpg scan_box=867,746,1039,878 size=700x537 on=page.jpg
2026-12-03 15:32:53 UTC  CROP  P09 P09_c01.jpg scan_box=596,1074,752,1200 size=700x565
2026-12-03 15:32:53 UTC  CROP  P09 P09_c02.jpg scan_box=1383,1105,1664,1245 size=700x349
2026-12-03 15:32:54 UTC  CROP  P15 P15_c01.jpg scan_box=916,2100,1244,2206 size=700x226
2026-12-03 15:32:54 UTC  CROP  P16 P16_c01.jpg scan_box=1207,247,1679,431 size=700x273 on=page.jpg
2026-12-03 15:32:54 UTC  CROP  P16 P16_c02.jpg scan_box=1323,383,1671,595 size=700x426 on=page.jpg
2026-12-03 15:32:55 UTC  CROP  P14 P14_c01.jpg scan_box=377,2018,645,2095 size=700x201
2026-12-03 15:33:46 UTC  CROP  P04 P04_c01.jpg scan_box=431,534,569,624 size=700x457
2026-12-03 15:33:46 UTC  CROP  P07 P07_c01.jpg scan_box=274,695,365,762 size=700x515 on=G02
2026-12-03 15:33:47 UTC  CROP  P09 P09_c03.jpg scan_box=993,1081,1223,1215 size=700x408
2026-12-03 15:33:47 UTC  CROP  P16 P16_c03.jpg scan_box=1563,311,1683,443 size=636x700 on=page.jpg
2026-12-03 15:34:26 UTC  READINGS  places=10 letters=18 seen_sha256=2eb6098605a0041af20dc794059daa9e3b363e9fdac8d96ac0e99a5a51167dec
2026-12-03 15:36:39 UTC  APPLY  places=10 changed=4 page_sha256=ca12f7592e9e3f146359b223af3ef6c1b3d20c2641612df3b566be199bcf9228 answers_sha256=64e5c4aff8dbb885edb544c3edb98759c3b705322e71ff220035f0bbc3ece9f1 unknown_commands=0
2026-12-03 15:36:39 UTC  DONE  all conditions hold
2026-12-03 15:53:47 UTC  DONE  all conditions hold
```
