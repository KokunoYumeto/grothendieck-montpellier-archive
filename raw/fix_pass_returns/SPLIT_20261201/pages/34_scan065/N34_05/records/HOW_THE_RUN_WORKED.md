# How the run worked: N34_05_34_065

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_05_34_065

Page: cote 34, scan 65. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 17:49:28 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=14
2026-12-01 17:50:30 UTC  CROP  P03 P03_c01.jpg scan_box=1367,205,1608,279 size=700x215
2026-12-01 17:50:30 UTC  CROP  P05 P05_c01.jpg scan_box=786,518,976,618 size=700x368
2026-12-01 17:50:30 UTC  CROP  P08 P08_c01.jpg scan_box=1355,676,1472,751 size=700x449
2026-12-01 17:50:30 UTC  CROP  P10 P10_c01.jpg scan_box=518,762,610,859 size=664x700
2026-12-01 17:50:31 UTC  CROP  P15 P15_c01.jpg scan_box=1281,894,1494,973 size=700x260
2026-12-01 17:50:31 UTC  CROP  P22 P22_c01.jpg scan_box=651,1245,764,1334 size=700x551
2026-12-01 17:50:31 UTC  CROP  P24 P24_c01.jpg scan_box=271,1365,355,1455 size=653x700
2026-12-01 17:50:31 UTC  CROP  P26 P26_c01.jpg scan_box=623,1427,865,1511 size=700x243
2026-12-01 17:50:32 UTC  CROP  P35 P35_c01.jpg scan_box=827,1750,1037,1831 size=700x270
2026-12-01 17:50:32 UTC  CROP  P35 P35_c02.jpg scan_box=1034,1744,1189,1826 size=700x370
2026-12-01 17:51:33 UTC  READINGS  places=10 letters=18 seen_sha256=765e11bd6ed755c4b9ade0180174b726ea7ebe08ce1b655b96b1bb4210363d88
2026-12-01 17:52:20 UTC  CROP  P05 P05_c02.jpg scan_box=1424,623,1635,694 size=700x236
2026-12-01 17:52:20 UTC  CROP  P24 P24_c02.jpg scan_box=1053,1414,1174,1496 size=700x474
2026-12-01 17:53:07 UTC  APPLY  places=10 changed=6 page_sha256=98720293a46819a40bac78d62722d12f00309d323a59dfd5655797eed9ffdbde answers_sha256=47f5d4e08e865d8576492c68ad157686cbc781d44341319cb080818a9409678f unknown_commands=0
2026-12-01 17:53:08 UTC  DONE  all conditions hold
2026-12-01 18:11:07 UTC  DONE  all conditions hold
```
