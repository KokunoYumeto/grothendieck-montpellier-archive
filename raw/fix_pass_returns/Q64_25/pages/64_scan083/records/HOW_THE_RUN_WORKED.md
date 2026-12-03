# How the run worked: Q64_25_64_083

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_25_64_083

Page: cote 64, scan 83. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:47 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:30 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=14
2026-12-03 15:40:20 UTC  CROP  P01 P01_c01.jpg scan_box=416,73,503,155 size=700x660
2026-12-03 15:40:20 UTC  CROP  P02 P02_c01.jpg scan_box=667,164,753,248 size=700x684
2026-12-03 15:40:21 UTC  CROP  P04 P04_c01.jpg scan_box=628,284,710,362 size=700x666
2026-12-03 15:40:21 UTC  CROP  P05 P05_c01.jpg scan_box=410,401,679,520 size=700x310
2026-12-03 15:40:21 UTC  CROP  P06 P06_c01.jpg scan_box=1033,386,1118,466 size=700x659
2026-12-03 15:40:22 UTC  CROP  P08 P08_c01.jpg scan_box=1352,513,1615,603 size=700x240
2026-12-03 15:40:22 UTC  CROP  P09 P09_c01.jpg scan_box=943,647,1034,743 size=664x700
2026-12-03 15:40:22 UTC  CROP  P10 P10_c01.jpg scan_box=435,971,557,1089 size=700x677
2026-12-03 15:40:22 UTC  CROP  P11 P11_c01.jpg scan_box=706,968,814,1042 size=700x480
2026-12-03 15:40:22 UTC  CROP  P12 P12_c01.jpg scan_box=998,1040,1338,1148 size=700x222
2026-12-03 15:40:23 UTC  CROP  P14 P14_c01.jpg scan_box=932,2065,1100,2175 size=700x458
2026-12-03 15:40:23 UTC  CROP  P14 P14_c02.jpg scan_box=1261,2175,1657,2298 size=700x217
2026-12-03 15:40:23 UTC  CROP  P15 P15_c01.jpg scan_box=16,2021,307,2197 size=700x423
2026-12-03 15:40:23 UTC  CROP  P15 P15_c02.jpg scan_box=142,2034,434,2205 size=700x410
2026-12-03 15:40:24 UTC  CROP  P15 P15_c03.jpg scan_box=15,2197,313,2330 size=700x312
2026-12-03 15:40:24 UTC  CROP  P15 P15_c04.jpg scan_box=67,2208,627,2361 size=700x191 on=page.jpg
2026-12-03 15:41:39 UTC  READINGS  places=13 letters=24 seen_sha256=e0215f50462158de58f08c98a24831428564682331b5d9406366cf6878b4e4e4
2026-12-03 15:42:04 UTC  CROP  P03 P03_c01.jpg scan_box=1337,169,1602,252 size=700x219 on=G01
2026-12-03 15:43:33 UTC  APPLY  places=13 changed=10 page_sha256=a9bfda5e52b729367b82f275934036937b64af703880394130b7178eb8be808e answers_sha256=361f9524a9cc9f84c726c06a31a2169f42d40197ee424f12d21e60bfd88b57a4 unknown_commands=0
2026-12-03 15:43:33 UTC  DONE  all conditions hold
2026-12-03 15:53:47 UTC  DONE  all conditions hold
```
