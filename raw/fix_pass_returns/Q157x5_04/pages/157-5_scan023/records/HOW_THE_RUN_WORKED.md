# How the run worked: Q157x5_04_157-5_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_04_157-5_023

Page: cote 157-5, scan 23. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 5 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:58 UTC  PLACES  places=11 pictures=7 his=0 placed_by_map=19
2026-12-03 15:45:51 UTC  CROP  P01 P01_c01.jpg scan_box=159,343,327,484 size=700x588 on=page.jpg
2026-12-03 15:45:51 UTC  CROP  P01 P01_c02.jpg scan_box=607,332,900,447 size=700x275
2026-12-03 15:45:52 UTC  CROP  P02 P02_c01.jpg scan_box=751,694,948,787 size=700x330
2026-12-03 15:45:52 UTC  CROP  P03 P03_c01.jpg scan_box=534,931,1086,1059 size=700x162
2026-12-03 15:45:52 UTC  CROP  P03 P03_c02.jpg scan_box=712,1129,922,1242 size=700x377
2026-12-03 15:45:53 UTC  CROP  P04 P04_c01.jpg scan_box=306,1472,385,1576 size=532x700
2026-12-03 15:45:53 UTC  CROP  P05 P05_c01.jpg scan_box=1119,1369,1668,1548 size=700x228 on=G04
2026-12-03 15:45:53 UTC  CROP  P06 P06_c01.jpg scan_box=305,1581,519,1662 size=700x265
2026-12-03 15:45:54 UTC  CROP  P10 P10_c01.jpg scan_box=648,1689,1056,1870 size=700x311
2026-12-03 15:45:54 UTC  CROP  P15 P15_c01.jpg scan_box=1322,2087,1659,2154 size=700x139 on=G05
2026-12-03 15:45:54 UTC  CROP  P17 P17_c01.jpg scan_box=843,2127,1071,2242 size=700x353
2026-12-03 15:45:55 UTC  CROP  P21 P21_c01.jpg scan_box=115,1098,515,1577 size=585x700
2026-12-03 15:45:55 UTC  CROP  P22 P22_c01.jpg scan_box=26,1806,425,2285 size=583x700 on=G04
2026-12-03 15:45:55 UTC  CROP  P22 P22_c02.jpg scan_box=23,1413,427,1827 size=683x700 on=G04
2026-12-03 15:48:36 UTC  READINGS  places=11 letters=11 seen_sha256=01691219783f89dd7d2343d358d0e480b82e6bbc8b7dd6d9474d3614b8054214
2026-12-03 15:48:53 UTC  CROP  P03 P03_c03.jpg scan_box=1274,1106,1667,1195 size=700x159
2026-12-03 15:57:51 UTC  APPLY  places=11 changed=9 page_sha256=4b9c28f8caf1674b69a2e10592a10e6401a318be0c2127035db85ba6b4bb8f05 answers_sha256=77c133bd18716a9587806b1eff41c17d0ab43c7feb99c810d26daa4a369b8f3c unknown_commands=2
2026-12-03 15:57:52 UTC  DONE  all conditions hold
2026-12-03 15:58:14 UTC  APPLY  places=11 changed=9 page_sha256=3169852f6f01a1e8a278f996ea2a00fd086f284098f24a57d1e8d3ee2275e787 answers_sha256=be850dad09c46a66ad9ed11f6b7cc6081d9a1dde69398ab17f56826a8b93bade unknown_commands=0
2026-12-03 15:58:14 UTC  DONE  all conditions hold
2026-12-03 16:03:17 UTC  DONE  all conditions hold
```
