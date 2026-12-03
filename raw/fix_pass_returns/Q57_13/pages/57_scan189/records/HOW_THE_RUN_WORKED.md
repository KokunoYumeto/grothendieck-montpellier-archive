# How the run worked: Q57_13_57_189

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_13_57_189

Page: cote 57, scan 189. Written by tools/done.py from out/progress.log, 2026-12-03 15:19:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:15:48 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-03 15:16:28 UTC  CROP  P01 P01_c01.jpg scan_box=709,138,898,233 size=700x352
2026-12-03 15:16:29 UTC  CROP  P02 P02_c01.jpg scan_box=574,254,950,338 size=700x156
2026-12-03 15:16:29 UTC  CROP  P02 P02_c02.jpg scan_box=909,270,1155,420 size=700x427
2026-12-03 15:16:29 UTC  CROP  P05 P05_c01.jpg scan_box=758,1100,1117,1182 size=700x160
2026-12-03 15:16:30 UTC  CROP  P09 P09_c01.jpg scan_box=1295,1642,1630,1737 size=700x199
2026-12-03 15:16:30 UTC  CROP  P09 P09_c02.jpg scan_box=1056,1701,1630,1801 size=700x122
2026-12-03 15:16:30 UTC  CROP  P10 P10_c01.jpg scan_box=655,1822,919,1897 size=700x199
2026-12-03 15:16:30 UTC  CROP  P11 P11_c01.jpg scan_box=126,1896,462,1987 size=700x190
2026-12-03 15:16:31 UTC  CROP  P12 P12_c01.jpg scan_box=727,1962,859,2023 size=700x323
2026-12-03 15:16:31 UTC  CROP  P12 P12_c02.jpg scan_box=1078,1944,1180,2011 size=700x460
2026-12-03 15:16:31 UTC  CROP  P12 P12_c03.jpg scan_box=1327,1955,1650,2112 size=700x340
2026-12-03 15:17:42 UTC  READINGS  places=7 letters=14 seen_sha256=423978a041b563097aa44f72dfc06f7eab01b3e66156197b4a999030a85fb982
2026-12-03 15:19:22 UTC  APPLY  places=7 changed=3 page_sha256=6d72bb872ff0084b0f7dee31d5cdfbfd7c96e4a2110751e71bbd4f24a12bae16 answers_sha256=74f7ff83103995ab5c9884e087fc413faeb6dbbf96ca5b26b6a2f2d4dacbb0aa unknown_commands=0
2026-12-03 15:19:22 UTC  DONE  all conditions hold
```
