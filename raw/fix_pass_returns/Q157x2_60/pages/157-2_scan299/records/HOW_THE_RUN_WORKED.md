# How the run worked: Q157x2_60_157-2_299

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_60_157-2_299

Page: cote 157-2, scan 299. Written by tools/done.py from out/progress.log, 2026-12-03 15:48:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:25 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=15
2026-12-03 15:45:14 UTC  CROP  P01 P01_c01.jpg scan_box=773,102,913,174 size=700x360
2026-12-03 15:45:14 UTC  CROP  P02 P02_c01.jpg scan_box=537,164,762,263 size=700x308
2026-12-03 15:45:14 UTC  CROP  P02 P02_c02.jpg scan_box=1263,151,1595,282 size=700x276
2026-12-03 15:45:14 UTC  CROP  P03 P03_c01.jpg scan_box=397,413,610,484 size=700x233
2026-12-03 15:45:15 UTC  CROP  P05 P05_c01.jpg scan_box=622,678,921,780 size=700x239
2026-12-03 15:45:15 UTC  CROP  P05 P05_c02.jpg scan_box=1033,661,1580,750 size=700x114
2026-12-03 15:45:15 UTC  CROP  P07 P07_c01.jpg scan_box=644,773,1212,866 size=700x115
2026-12-03 15:45:15 UTC  CROP  P08 P08_c01.jpg scan_box=1055,864,1445,934 size=700x126
2026-12-03 15:45:16 UTC  CROP  P13 P13_c01.jpg scan_box=695,1937,1014,2019 size=700x180
2026-12-03 15:45:16 UTC  CROP  P13 P13_c02.jpg scan_box=1124,1897,1479,1970 size=700x144
2026-12-03 15:45:16 UTC  CROP  P14 P14_c01.jpg scan_box=901,2187,1255,2266 size=700x156
2026-12-03 15:45:16 UTC  CROP  P15 P15_c01.jpg scan_box=841,2259,967,2331 size=700x400
2026-12-03 15:46:25 UTC  READINGS  places=9 letters=9 seen_sha256=c0c26f043bd75b66afb68e4ff260aaa020401366b4593de271378284e7d79a36
2026-12-03 15:47:26 UTC  CROP  X01 X01_c01.jpg scan_box=1345,384,1445,452 size=700x476 on=G02
2026-12-03 15:48:20 UTC  APPLY  places=9 changed=8 page_sha256=7dda55051e9cb3d4429cccf2579febe60aafcc9213492d322b75ae01d1ab8172 answers_sha256=09e194a511ed01001209b83441448f027cee2cc0a5e2bf39453de3e9a8dfdd0d unknown_commands=0
2026-12-03 15:48:20 UTC  DONE  all conditions hold
```
