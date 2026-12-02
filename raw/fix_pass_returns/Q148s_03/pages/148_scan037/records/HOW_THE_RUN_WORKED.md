# How the run worked: Q148s_03_148_037

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q148s_03_148_037

Page: cote 148, scan 37. Written by tools/done.py from out/progress.log, 2026-12-02 15:49:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:17 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=35
2026-12-02 15:44:57 UTC  CROP  P01 P01_c01.jpg scan_box=399,231,575,390 size=700x632
2026-12-02 15:44:57 UTC  CROP  P01 P01_c02.jpg scan_box=641,232,764,398 size=519x700
2026-12-02 15:44:57 UTC  CROP  P02 P02_c01.jpg scan_box=1331,499,1456,586 size=700x487
2026-12-02 15:44:58 UTC  CROP  P03 P03_c01.jpg scan_box=302,747,515,881 size=700x440
2026-12-02 15:44:58 UTC  CROP  P04 P04_c01.jpg scan_box=1017,917,1132,984 size=700x408
2026-12-02 15:44:58 UTC  CROP  P21 P21_c01.jpg scan_box=934,1739,1118,1830 size=700x346
2026-12-02 15:44:58 UTC  CROP  P33 P33_c01.jpg scan_box=1050,1924,1174,1994 size=700x395
2026-12-02 15:44:59 UTC  CROP  P16 P16_c01.jpg scan_box=592,1474,801,1581 size=700x358
2026-12-02 15:44:59 UTC  CROP  P35 P35_c01.jpg scan_box=753,2135,1194,2226 size=700x144
2026-12-02 15:44:59 UTC  CROP  P35 P35_c02.jpg scan_box=1237,2115,1518,2224 size=700x272
2026-12-02 15:45:28 UTC  CROP  P37 P37_c01.jpg scan_box=77,2159,378,2234 size=700x174 on=G04
2026-12-02 15:46:07 UTC  READINGS  places=8 letters=11 seen_sha256=458225b87ca0b4790a2fc1fc6d333d808b1544ddbf17b727575491375064b006
2026-12-02 15:49:11 UTC  APPLY  places=8 changed=6 page_sha256=328926c941605936d9df876130fe2c611e2709e95cb5ab7eb61c7a69b2cbfe1b answers_sha256=aa72abae02788ae6fa531a31f3480b2c133b09dceae6200bfd98705b90474761 unknown_commands=0
2026-12-02 15:49:11 UTC  DONE  all conditions hold
```
