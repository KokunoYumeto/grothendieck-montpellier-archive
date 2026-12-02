# How the run worked: Q42_01_42_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q42_01_42_003

Page: cote 42, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:01:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:14 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=11
2026-12-02 11:36:16 UTC  CROP  P01 P01_c01.jpg scan_box=459,82,565,170 size=700x581
2026-12-02 11:36:16 UTC  CROP  P02 P02_c01.jpg scan_box=711,75,831,170 size=700x554
2026-12-02 11:36:17 UTC  CROP  P03 P03_c01.jpg scan_box=654,216,773,272 size=700x329
2026-12-02 11:36:17 UTC  CROP  P05 P05_c01.jpg scan_box=298,306,553,387 size=700x222
2026-12-02 11:36:17 UTC  CROP  P06 P06_c01.jpg scan_box=1063,288,1206,374 size=700x421
2026-12-02 11:36:17 UTC  CROP  P07 P07_c01.jpg scan_box=750,408,833,492 size=692x700
2026-12-02 11:36:17 UTC  CROP  P07 P07_c02.jpg scan_box=566,502,811,601 size=700x283
2026-12-02 11:36:18 UTC  CROP  P08 P08_c01.jpg scan_box=862,717,1169,822 size=700x239
2026-12-02 11:36:18 UTC  CROP  P09 P09_c01.jpg scan_box=354,1363,762,1459 size=700x165
2026-12-02 11:36:18 UTC  CROP  P10 P10_c01.jpg scan_box=974,1449,1450,1550 size=700x149
2026-12-02 11:36:18 UTC  CROP  P11 P11_c01.jpg scan_box=943,1531,1391,1615 size=700x131
2026-12-02 11:36:18 UTC  CROP  P12 P12_c01.jpg scan_box=45,852,325,1257 size=484x700 on=page.jpg
2026-12-02 11:37:24 UTC  CROP  P11 P11_c02.jpg scan_box=1389,1529,1661,1612 size=700x214
2026-12-02 11:37:24 UTC  CROP  P04 P04_c01.jpg scan_box=1266,208,1401,298 size=700x467
2026-12-02 11:37:53 UTC  READINGS  places=11 letters=21 seen_sha256=75741a3c4c62fda86074b011318b53fcec589ffe03a65367e1b6c6511fa24686
2026-12-02 11:39:13 UTC  CROP  X01 X01_c01.jpg scan_box=1268,210,1399,301 size=700x486 on=G01
2026-12-02 11:40:35 UTC  APPLY  places=11 changed=9 page_sha256=bbc1754d1332047ac5f41248f84f68c3f8bcdba93e7f0f53ed991da78ebacfd2 answers_sha256=3ca9190673743a9b17d3fdf3727dd5dac934c1cc6bd686fea23b7a6f570d4b02 unknown_commands=0
2026-12-02 11:40:35 UTC  DONE  all conditions hold
2026-12-02 12:01:46 UTC  DONE  all conditions hold
```
