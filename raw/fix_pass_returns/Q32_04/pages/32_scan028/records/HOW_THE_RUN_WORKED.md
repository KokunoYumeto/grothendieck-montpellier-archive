# How the run worked: Q32_04_32_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q32_04_32_028

Page: cote 32, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 15:33:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:28:07 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=4
2026-12-03 15:29:48 UTC  CROP  P01 P01_c01.jpg scan_box=938,16,1027,61 size=700x354
2026-12-03 15:29:49 UTC  CROP  P02 P02_c01.jpg scan_box=771,259,961,351 size=700x339
2026-12-03 15:29:49 UTC  CROP  P02 P02_c02.jpg scan_box=682,396,816,447 size=700x266
2026-12-03 15:29:49 UTC  CROP  P02 P02_c03.jpg scan_box=593,895,707,970 size=700x461
2026-12-03 15:29:49 UTC  CROP  P02 P02_c04.jpg scan_box=827,895,1115,981 size=700x209
2026-12-03 15:29:50 UTC  CROP  P03 P03_c01.jpg scan_box=1020,993,1139,1049 size=700x329
2026-12-03 15:29:50 UTC  CROP  P03 P03_c02.jpg scan_box=952,999,1020,1043 size=700x453
2026-12-03 15:29:50 UTC  CROP  P04 P04_c01.jpg scan_box=636,1366,719,1452 size=676x700
2026-12-03 15:29:50 UTC  CROP  P04 P04_c02.jpg scan_box=797,1382,866,1450 size=700x690
2026-12-03 15:31:28 UTC  READINGS  places=4 letters=8 seen_sha256=e05982898beb3a56c3c21989e4bcd068c27764a871f64015c086ef105b54d9b7
2026-12-03 15:33:26 UTC  APPLY  places=4 changed=0 page_sha256=8027ddf76e2b4e3730251fa6f3e623f3018d901409e352a9d338042176f9a8bc answers_sha256=5ccaf88f50ee38f1ec35d5448274d9fc6ab6ae93e30b05e8ab6bc52fad784af2 unknown_commands=0
2026-12-03 15:33:27 UTC  DONE  all conditions hold
```
