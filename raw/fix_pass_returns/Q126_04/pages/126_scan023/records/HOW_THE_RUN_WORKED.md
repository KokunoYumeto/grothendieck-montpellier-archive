# How the run worked: Q126_04_126_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_04_126_023

Page: cote 126, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 13:02:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:44:16 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=20
2026-12-02 12:45:24 UTC  CROP  P01 P01_c01.jpg scan_box=554,80,692,218 size=700x700 on=page.jpg
2026-12-02 12:45:24 UTC  CROP  P02 P02_c01.jpg scan_box=597,319,832,400 size=700x241
2026-12-02 12:45:24 UTC  CROP  P05 P05_c01.jpg scan_box=1107,428,1497,535 size=700x192
2026-12-02 12:45:24 UTC  CROP  P08 P08_c01.jpg scan_box=600,863,1165,978 size=700x142
2026-12-02 12:45:24 UTC  CROP  P09 P09_c01.jpg scan_box=521,968,728,1055 size=700x294
2026-12-02 12:45:25 UTC  CROP  P16 P16_c01.jpg scan_box=411,1903,786,2023 size=700x224
2026-12-02 12:45:25 UTC  CROP  P17 P17_c01.jpg scan_box=1040,1906,1332,1989 size=700x199
2026-12-02 12:45:25 UTC  CROP  P20 P20_c01.jpg scan_box=1304,1984,1467,2112 size=700x550
2026-12-02 12:46:10 UTC  READINGS  places=8 letters=16 seen_sha256=0f2aeff90659199d43f09104c52ac891147d69bcd70530094f7483791d3e8964
2026-12-02 12:47:50 UTC  CROP  X01 X01_c01.jpg scan_box=1291,328,1529,416 size=700x259 on=G01
2026-12-02 12:47:51 UTC  CROP  X01 X01_c02.jpg scan_box=298,436,456,519 size=700x368 on=G01
2026-12-02 12:47:51 UTC  CROP  P08 P08_c02.jpg scan_box=638,866,841,954 size=700x303
2026-12-02 12:49:25 UTC  APPLY  places=8 changed=4 page_sha256=4e969608e66948e6b5d8a8822d4fba9a646b736370bbf7e9cd5a891b0876d329 answers_sha256=8ca913dcbfb563584f71438e3e74b551104625cee5c101cb70c050832b5a3103 unknown_commands=0
2026-12-02 12:49:25 UTC  DONE  all conditions hold
2026-12-02 13:02:03 UTC  DONE  all conditions hold
```
