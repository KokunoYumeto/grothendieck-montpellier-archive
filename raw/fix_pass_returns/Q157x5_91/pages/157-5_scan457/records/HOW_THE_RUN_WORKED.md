# How the run worked: Q157x5_91_157-5_457

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_91_157-5_457

Page: cote 157-5, scan 457. Written by tools/done.py from out/progress.log, 2026-12-03 15:28:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:08:54 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=42
2026-12-03 15:09:30 UTC  CROP  P05 P05_c01.jpg scan_box=1202,497,1385,608 size=700x425
2026-12-03 15:09:30 UTC  CROP  P07 P07_c01.jpg scan_box=213,787,343,862 size=700x404
2026-12-03 15:09:31 UTC  CROP  P08 P08_c01.jpg scan_box=324,862,515,944 size=700x301
2026-12-03 15:09:31 UTC  CROP  P12 P12_c01.jpg scan_box=215,1054,348,1142 size=700x463
2026-12-03 15:09:31 UTC  CROP  P16 P16_c01.jpg scan_box=722,1160,886,1248 size=700x376
2026-12-03 15:09:31 UTC  CROP  P17 P17_c01.jpg scan_box=1297,1131,1525,1222 size=700x279
2026-12-03 15:09:32 UTC  CROP  P19 P19_c01.jpg scan_box=999,1330,1116,1418 size=700x526
2026-12-03 15:09:32 UTC  CROP  P23 P23_c01.jpg scan_box=1040,1504,1247,1642 size=700x467
2026-12-03 15:09:32 UTC  CROP  P24 P24_c01.jpg scan_box=1420,1521,1629,1588 size=700x224
2026-12-03 15:09:33 UTC  CROP  P26 P26_c01.jpg scan_box=679,1725,885,1825 size=700x340
2026-12-03 15:09:33 UTC  CROP  P29 P29_c01.jpg scan_box=265,1853,562,1948 size=700x224
2026-12-03 15:09:33 UTC  CROP  P31 P31_c01.jpg scan_box=353,1930,572,2012 size=700x262
2026-12-03 15:09:33 UTC  CROP  P36 P36_c01.jpg scan_box=1215,1961,1291,2055 size=566x700
2026-12-03 15:09:34 UTC  CROP  P38 P38_c01.jpg scan_box=916,2150,1229,2236 size=700x192
2026-12-03 15:09:34 UTC  CROP  P41 P41_c01.jpg scan_box=1378,2200,1519,2288 size=700x437 on=G04
2026-12-03 15:10:29 UTC  CROP  P08 P08_c02.jpg scan_box=1444,770,1628,861 size=700x346
2026-12-03 15:10:30 UTC  CROP  P38 P38_c02.jpg scan_box=667,2155,890,2243 size=700x276 on=G04
2026-12-03 15:10:53 UTC  READINGS  places=15 letters=15 seen_sha256=77683f8aacf2f68b9a3023169b02d943618e244e2022693b9251fbcfa2cb5603
2026-12-03 15:11:48 UTC  CROP  P26 P26_c02.jpg scan_box=825,1743,957,1817 size=700x392
2026-12-03 15:11:48 UTC  CROP  P31 P31_c02.jpg scan_box=406,1933,599,2007 size=700x268
2026-12-03 15:13:17 UTC  APPLY  places=15 changed=8 page_sha256=22be1f503e18bb94b853e378df0c7d111efa317654ac5a456f8288d8fdeb15b4 answers_sha256=e6903d46c98dd3d36ba9ce95c4c8c44b08790a6f4041cd79e9b5a8ca90017509 unknown_commands=0
2026-12-03 15:13:17 UTC  DONE  all conditions hold
2026-12-03 15:28:31 UTC  DONE  all conditions hold
```
