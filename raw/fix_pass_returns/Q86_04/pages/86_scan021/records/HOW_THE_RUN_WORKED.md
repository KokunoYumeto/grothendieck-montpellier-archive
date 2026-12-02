# How the run worked: Q86_04_86_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_04_86_021

Page: cote 86, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 13:57:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:19:22 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=25
2026-12-02 13:21:02 UTC  CROP  P01 P01_c01.jpg scan_box=465,53,726,133 size=700x215
2026-12-02 13:21:02 UTC  CROP  P02 P02_c01.jpg scan_box=1458,250,1535,308 size=700x527
2026-12-02 13:21:03 UTC  CROP  P04 P04_c01.jpg scan_box=820,336,902,403 size=700x572
2026-12-02 13:21:03 UTC  CROP  P06 P06_c01.jpg scan_box=1216,324,1318,396 size=700x494
2026-12-02 13:21:03 UTC  CROP  P10 P10_c01.jpg scan_box=406,713,797,845 size=700x236
2026-12-02 13:21:03 UTC  CROP  P10 P10_c02.jpg scan_box=781,702,1170,834 size=700x238
2026-12-02 13:21:03 UTC  CROP  P14 P14_c01.jpg scan_box=844,1387,988,1474 size=700x423
2026-12-02 13:21:03 UTC  CROP  P15 P15_c01.jpg scan_box=284,1520,465,1614 size=700x364
2026-12-02 13:21:04 UTC  CROP  P16 P16_c01.jpg scan_box=1173,1468,1302,1556 size=700x478
2026-12-02 13:21:04 UTC  CROP  P20 P20_c01.jpg scan_box=846,1766,1059,1872 size=700x348
2026-12-02 13:21:04 UTC  CROP  P23 P23_c01.jpg scan_box=516,2134,827,2227 size=700x209
2026-12-02 13:21:04 UTC  CROP  P24 P24_c01.jpg scan_box=318,2223,794,2336 size=700x166
2026-12-02 13:21:04 UTC  CROP  P25 P25_c01.jpg scan_box=1011,2226,1336,2319 size=700x200
2026-12-02 13:23:27 UTC  CROP  P03 P03_c01.jpg scan_box=549,331,796,417 size=700x244
2026-12-02 13:24:25 UTC  READINGS  places=12 letters=23 seen_sha256=8f5c4c2eada81a0e08d7c9484c81479b4d724779c88a7841e54ce7dff45e5344
2026-12-02 13:26:58 UTC  APPLY  places=12 changed=6 page_sha256=b9fd5eed1051918398a4474b7aa1ba16a4eb99590981deed9dc95580db267cd9 answers_sha256=4fffa3e676c7892c049ac4ad505511e8cfbd0065990493d82c86a4baf628dcdb unknown_commands=0
2026-12-02 13:26:58 UTC  DONE  all conditions hold
2026-12-02 13:57:13 UTC  DONE  all conditions hold
```
