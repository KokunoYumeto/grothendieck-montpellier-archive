# How the run worked: FIXA69_83_123

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA69_83_123

Page: cote 83, scan 123. Written by tools/done.py from out/progress.log, 2026-12-01 15:37:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:10:38 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=6
2026-12-01 15:11:05 UTC  CROP  P01 P01_c01.jpg scan_box=482,164,894,320 size=700x265
2026-12-01 15:11:05 UTC  CROP  P01 P01_c02.jpg scan_box=441,341,698,449 size=700x294
2026-12-01 15:11:05 UTC  CROP  P01 P01_c03.jpg scan_box=1092,345,1422,482 size=700x291
2026-12-01 15:11:05 UTC  CROP  P01 P01_c04.jpg scan_box=1449,340,1670,433 size=700x295
2026-12-01 15:11:05 UTC  CROP  P02 P02_c01.jpg scan_box=1275,470,1608,570 size=700x210
2026-12-01 15:11:05 UTC  CROP  P05 P05_c01.jpg scan_box=1290,942,1490,1055 size=700x396
2026-12-01 15:11:05 UTC  CROP  P06 P06_c01.jpg scan_box=268,1094,653,1198 size=700x189
2026-12-01 15:11:05 UTC  CROP  P09 P09_c01.jpg scan_box=563,1300,1071,1406 size=700x146
2026-12-01 15:11:05 UTC  CROP  P11 P11_c01.jpg scan_box=261,1868,713,1986 size=700x183
2026-12-01 15:11:05 UTC  CROP  P12 P12_c01.jpg scan_box=19,347,415,1105 size=366x700 on=page.jpg
2026-12-01 15:11:27 UTC  READINGS  places=8 letters=12 seen_sha256=fa02eb3f2f4209fe967cb56ea936cff505fdcaf7fddbe95a45f39f9ddb50e4b6
2026-12-01 15:11:42 UTC  CROP  P01 P01_c05.jpg scan_box=487,253,649,326 size=700x315
2026-12-01 15:11:42 UTC  CROP  P13 P13_c01.jpg scan_box=7,1705,205,1887 size=700x643
2026-12-01 15:11:42 UTC  CROP  P12 P12_c02.jpg scan_box=31,514,267,842 size=504x700 on=page.jpg
2026-12-01 15:12:13 UTC  APPLY  places=8 changed=2 page_sha256=35918184ff8ebf265783222b593378aa1433540468a61fdbf37abaff74d2e9f1 answers_sha256=ca2301d0f3017625f342adad7c675defa55f0e55b3d5e9e8aa31882bf1239f36 unknown_commands=0
2026-12-01 15:12:14 UTC  DONE  all conditions hold
2026-12-01 15:37:29 UTC  DONE  all conditions hold
```
