# How the run worked: Q137_12_137_059

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_12_137_059

Page: cote 137, scan 59. Written by tools/done.py from out/progress.log, 2026-12-03 14:48:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:41:49 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=7
2026-12-03 14:43:39 UTC  CROP  P01 P01_c01.jpg scan_box=464,2097,720,2183 size=700x235 on=G03
2026-12-03 14:43:40 UTC  CROP  P02 P02_c01.jpg scan_box=712,2003,1087,2103 size=700x187 on=G03
2026-12-03 14:43:40 UTC  CROP  P02 P02_c02.jpg scan_box=177,2012,654,2123 size=700x163 on=G03
2026-12-03 14:43:40 UTC  CROP  P03 P03_c01.jpg scan_box=638,1929,913,2035 size=700x270 on=G03
2026-12-03 14:43:40 UTC  CROP  P04 P04_c01.jpg scan_box=479,1439,842,1692 size=700x488 on=G02
2026-12-03 14:43:40 UTC  CROP  P04 P04_c02.jpg scan_box=955,1503,1331,1612 size=700x203 on=G02
2026-12-03 14:43:40 UTC  CROP  P05 P05_c01.jpg scan_box=761,942,1224,1039 size=700x147 on=G01
2026-12-03 14:43:41 UTC  CROP  P06 P06_c01.jpg scan_box=332,803,821,906 size=700x147 on=G01
2026-12-03 14:43:41 UTC  CROP  P07 P07_c01.jpg scan_box=301,699,832,814 size=700x152 on=G01
2026-12-03 14:45:00 UTC  CROP  X01 X01_c01.jpg scan_box=150,1501,647,1710 size=700x294 on=G02
2026-12-03 14:45:01 UTC  READINGS  places=7 letters=14 seen_sha256=0e220dd81ab2e4298ab23063272afd8403727df05884369ff63afc9a5ffe478d
2026-12-03 14:48:40 UTC  APPLY  places=7 changed=6 page_sha256=d1d39199975ee7dea3afa979c0864b082080241e0e9ffe3be5a472bbf3b38476 answers_sha256=05941a560d81f8313e7f7e7874b1129b76f48fae488d70eaea8ddd4a4ccde8e9 unknown_commands=0
2026-12-03 14:48:40 UTC  DONE  all conditions hold
```
