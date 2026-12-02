# How the run worked: Q134x2_07_134-2_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_07_134-2_077

Page: cote 134-2, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 19:38:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:32:23 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=28
2026-12-02 19:33:39 UTC  CROP  P01 P01_c01.jpg scan_box=778,76,931,176 size=700x458 on=page.jpg
2026-12-02 19:33:40 UTC  CROP  P02 P02_c01.jpg scan_box=677,160,789,233 size=700x456
2026-12-02 19:33:41 UTC  CROP  P06 P06_c01.jpg scan_box=1039,470,1390,544 size=700x148
2026-12-02 19:33:42 UTC  CROP  P08 P08_c01.jpg scan_box=849,541,963,626 size=700x522
2026-12-02 19:33:42 UTC  CROP  P13 P13_c01.jpg scan_box=406,1482,693,1559 size=700x188
2026-12-02 19:33:43 UTC  CROP  P14 P14_c01.jpg scan_box=1222,1465,1647,1556 size=700x150
2026-12-02 19:33:44 UTC  CROP  P23 P23_c01.jpg scan_box=1271,1954,1392,2023 size=700x399
2026-12-02 19:33:44 UTC  CROP  P24 P24_c01.jpg scan_box=1342,2035,1443,2089 size=700x374
2026-12-02 19:33:45 UTC  CROP  P28 P28_c01.jpg scan_box=1545,2077,1652,2157 size=700x523
2026-12-02 19:33:46 UTC  CROP  P30 P30_c01.jpg scan_box=40,2233,173,2342 size=700x574 on=page.jpg
2026-12-02 19:35:29 UTC  READINGS  places=10 letters=19 seen_sha256=ce9e0f843da13e429420e524519721c8b5a36447d31478469758bc10003fdc01
2026-12-02 19:37:24 UTC  CROP  P30 P30_c02.jpg scan_box=40,529,377,642 size=700x235 on=page.jpg
2026-12-02 19:37:25 UTC  CROP  X01 X01_c01.jpg scan_box=465,384,554,489 size=593x700 on=page.jpg
2026-12-02 19:37:26 UTC  CROP  X02 X02_c01.jpg scan_box=501,1720,598,1833 size=601x700 on=page.jpg
2026-12-02 19:38:54 UTC  APPLY  places=10 changed=6 page_sha256=cf2fef3477c4ca95a2c917e8c8010e86f4c9290820fdc54159e417507d59cf92 answers_sha256=d491d0fc1a50f38e54e2ba428ad921052c4bcbccad4ba055a6d7c12ccba5eadb unknown_commands=0
2026-12-02 19:38:55 UTC  DONE  all conditions hold
```
