# How the run worked: Q105_01_105_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_01_105_032

Page: cote 105, scan 32. Written by tools/done.py from out/progress.log, 2026-12-02 12:15:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:06:30 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=14
2026-12-02 12:07:08 UTC  CROP  P01 P01_c01.jpg scan_box=515,164,1020,320 size=700x216
2026-12-02 12:07:09 UTC  CROP  P01 P01_c02.jpg scan_box=1057,169,1356,274 size=700x246
2026-12-02 12:07:09 UTC  CROP  P02 P02_c01.jpg scan_box=894,265,1152,374 size=700x296
2026-12-02 12:07:09 UTC  CROP  P03 P03_c01.jpg scan_box=259,394,457,576 size=700x643 on=page.jpg
2026-12-02 12:07:10 UTC  CROP  P04 P04_c01.jpg scan_box=1103,643,1327,737 size=700x294
2026-12-02 12:07:10 UTC  CROP  P05 P05_c01.jpg scan_box=274,867,701,987 size=700x197
2026-12-02 12:07:11 UTC  CROP  P06 P06_c01.jpg scan_box=1383,849,1510,940 size=700x502
2026-12-02 12:07:11 UTC  CROP  P07 P07_c01.jpg scan_box=1821,1078,1939,1211 size=621x700
2026-12-02 12:07:12 UTC  CROP  P09 P09_c01.jpg scan_box=913,1320,1159,1442 size=700x347
2026-12-02 12:07:12 UTC  CROP  P10 P10_c01.jpg scan_box=284,1605,470,1749 size=700x542
2026-12-02 12:07:13 UTC  CROP  P11 P11_c01.jpg scan_box=1119,1586,1475,1732 size=700x287
2026-12-02 12:07:13 UTC  CROP  P12 P12_c01.jpg scan_box=316,1881,481,1970 size=700x378
2026-12-02 12:07:14 UTC  CROP  P14 P14_c01.jpg scan_box=1256,2038,1806,2194 size=700x199 on=page.jpg
2026-12-02 12:09:00 UTC  READINGS  places=12 letters=24 seen_sha256=e0489c116ddb77fc6997a1ee0b032a685b74f508fcb095a80ee5c91b2aeafcb9
2026-12-02 12:10:41 UTC  CROP  X01 X01_c01.jpg scan_box=1830,172,1985,296 size=700x560 on=G01
2026-12-02 12:12:21 UTC  APPLY  places=12 changed=5 page_sha256=a44864e7df8065cf471dac5d74027dd26eb32c49ba8454fa4d6e7d0632d58fb8 answers_sha256=87c2e432e316a2e8769b22bd34dc2f9bc6efa8fe8feee1bad6602b4730339f82 unknown_commands=0
2026-12-02 12:12:21 UTC  DONE  all conditions hold
2026-12-02 12:14:45 UTC  APPLY  places=12 changed=5 page_sha256=a44864e7df8065cf471dac5d74027dd26eb32c49ba8454fa4d6e7d0632d58fb8 answers_sha256=4fa9b20672fb84d6335e2f92b38b2c33eac30af65ebde86f25e88ed956683840 unknown_commands=0
2026-12-02 12:14:45 UTC  DONE  all conditions hold
2026-12-02 12:15:37 UTC  DONE  all conditions hold
```
