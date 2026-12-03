# How the run worked: Q157x3_10_157-3_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_10_157-3_049

Page: cote 157-3, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 17:18:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:52:20 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=12
2026-12-03 16:53:30 UTC  CROP  P02 P02_c01.jpg scan_box=549,192,627,280 size=620x700
2026-12-03 16:53:30 UTC  CROP  P02 P02_c02.jpg scan_box=642,179,814,263 size=700x342
2026-12-03 16:53:31 UTC  CROP  P03 P03_c01.jpg scan_box=647,306,758,374 size=700x429
2026-12-03 16:53:31 UTC  CROP  P05 P05_c01.jpg scan_box=1459,1029,1579,1096 size=700x391
2026-12-03 16:53:31 UTC  CROP  P06 P06_c01.jpg scan_box=1098,1138,1387,1219 size=700x196
2026-12-03 16:53:31 UTC  CROP  P08 P08_c01.jpg scan_box=244,1679,669,1843 size=700x270
2026-12-03 16:53:31 UTC  CROP  P09 P09_c01.jpg scan_box=684,1671,949,1790 size=700x314
2026-12-03 16:53:32 UTC  CROP  P10 P10_c01.jpg scan_box=845,1783,926,1879 size=591x700
2026-12-03 16:53:32 UTC  CROP  P13 P13_c01.jpg scan_box=25,1691,424,2311 size=450x700 on=G03
2026-12-03 16:53:32 UTC  CROP  P13 P13_c02.jpg scan_box=333,1504,666,2077 size=407x700 on=G03
2026-12-03 16:53:32 UTC  CROP  P13 P13_c03.jpg scan_box=570,1420,850,1839 size=468x700 on=G03
2026-12-03 16:56:10 UTC  READINGS  places=8 letters=8 seen_sha256=75e37399f7864fdf41e940dc7dc135aacbda69f2e9819a51afe253e3322e462c
2026-12-03 17:00:25 UTC  APPLY  places=8 changed=7 page_sha256=649b5a5afe9662ddf4574f5de4f48ceb7722d724a59416c7e3c8687dde8b88e5 answers_sha256=f2264ee3ddee620f61d2b46c2e01a87d5a0d7402895564f91b42c84c96c95515 unknown_commands=0
2026-12-03 17:00:25 UTC  DONE  all conditions hold
2026-12-03 17:18:31 UTC  DONE  all conditions hold
```
