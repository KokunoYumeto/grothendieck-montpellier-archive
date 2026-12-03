# How the run worked: Q134x2_09_134-2_125

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_09_134-2_125

Page: cote 134-2, scan 125. Written by tools/done.py from out/progress.log, 2026-12-03 08:20:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| mine | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:15:34 UTC  PLACES  places=2 pictures=9 his=0 placed_by_map=24
2026-12-03 08:16:26 UTC  CROP  P07 P07_c01.jpg scan_box=628,568,714,625 size=700x464
2026-12-03 08:16:27 UTC  CROP  P07 P07_c02.jpg scan_box=836,558,1032,629 size=700x254
2026-12-03 08:16:27 UTC  CROP  P12 P12_c01.jpg scan_box=998,951,1062,1013 size=700x678
2026-12-03 08:16:27 UTC  CROP  P23 P23_c01.jpg scan_box=1052,1879,1209,1936 size=700x254 on=G08
2026-12-03 08:16:27 UTC  CROP  P21 P21_c01.jpg scan_box=1251,1497,1495,1541 size=700x126 on=G07
2026-12-03 08:17:19 UTC  READINGS  places=2 letters=2 seen_sha256=6588772b5345a93bcc9cb2e4e9261d17534fb7dcc90e7d65a7b1d0c4fd5c444b
2026-12-03 08:19:49 UTC  APPLY  places=2 changed=2 page_sha256=dfe4308afee83c48b99096a97d936465d2c6beb0a82fb01e8056a6b34ae3f59c answers_sha256=15a79cc9420968f0c3517b2a923ecb9336840969fcc3a0707f93cdfc9c2934a4 unknown_commands=0
2026-12-03 08:19:49 UTC  DONE  all conditions hold
2026-12-03 08:20:13 UTC  DONE  all conditions hold
```
