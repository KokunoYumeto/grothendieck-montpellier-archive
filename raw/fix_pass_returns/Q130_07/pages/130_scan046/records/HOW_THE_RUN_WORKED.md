# How the run worked: Q130_07_130_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_07_130_046

Page: cote 130, scan 46. Written by tools/done.py from out/progress.log, 2026-12-03 08:22:33 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:08:41 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=4
2026-12-03 08:10:32 UTC  CROP  P01 P01_c01.jpg scan_box=1108,220,1587,346 size=700x184
2026-12-03 08:10:33 UTC  CROP  P01 P01_c02.jpg scan_box=1236,378,1480,471 size=700x267
2026-12-03 08:10:33 UTC  CROP  P01 P01_c03.jpg scan_box=630,1005,731,1132 size=557x700
2026-12-03 08:10:33 UTC  CROP  P02 P02_c01.jpg scan_box=907,1497,1098,1620 size=700x451
2026-12-03 08:10:33 UTC  CROP  P03 P03_c01.jpg scan_box=660,1954,724,1984 size=700x328
2026-12-03 08:10:33 UTC  CROP  P04 P04_c01.jpg scan_box=1083,1968,1192,2047 size=700x507
2026-12-03 08:10:33 UTC  CROP  P04 P04_c02.jpg scan_box=432,2090,987,2137 size=700x59
2026-12-03 08:10:33 UTC  CROP  P06 P06_c01.jpg scan_box=69,1879,140,1973 size=529x700 on=G03
2026-12-03 08:11:31 UTC  READINGS  places=5 letters=10 seen_sha256=5e8ed1b1051434605b4d8b995c9b93a27d17d5e9d1c758da1311c12fcdbffebc
2026-12-03 08:14:09 UTC  APPLY  places=5 changed=3 page_sha256=caaa27a0c0266b42f21a135b0496d3771b1822a7a76a6a83de754000da43b4c5 answers_sha256=f8f451d6b571b8427874a346bebc3d38f6934747dd722ca5c5b2f281c793021c unknown_commands=0
2026-12-03 08:14:09 UTC  DONE  all conditions hold
2026-12-03 08:22:33 UTC  DONE  all conditions hold
```
