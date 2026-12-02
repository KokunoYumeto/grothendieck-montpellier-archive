# How the run worked: Q156x4sm_13_156-4_084

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4sm_13_156-4_084

Page: cote 156-4, scan 84. Written by tools/done.py from out/progress.log, 2026-12-02 15:47:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:08 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=12
2026-12-02 15:44:01 UTC  CROP  P02 P02_c01.jpg scan_box=844,595,986,691 size=700x473
2026-12-02 15:44:01 UTC  CROP  P03 P03_c01.jpg scan_box=671,756,753,922 size=346x700
2026-12-02 15:44:01 UTC  CROP  P04 P04_c01.jpg scan_box=233,1107,313,1193 size=651x700
2026-12-02 15:44:02 UTC  CROP  P07 P07_c01.jpg scan_box=1424,1671,1580,1781 size=700x494
2026-12-02 15:44:02 UTC  CROP  P08 P08_c01.jpg scan_box=1126,1765,1354,1854 size=700x273
2026-12-02 15:44:02 UTC  CROP  P09 P09_c01.jpg scan_box=417,1910,564,1997 size=700x414
2026-12-02 15:44:02 UTC  CROP  P10 P10_c01.jpg scan_box=929,1864,1082,1951 size=700x398
2026-12-02 15:44:02 UTC  CROP  P11 P11_c01.jpg scan_box=272,2002,888,2107 size=700x119
2026-12-02 15:44:02 UTC  CROP  P12 P12_c01.jpg scan_box=1129,2131,1588,2225 size=700x143
2026-12-02 15:44:03 UTC  CROP  P13 P13_c01.jpg scan_box=15,1255,510,1618 size=700x513 on=page.jpg
2026-12-02 15:44:03 UTC  CROP  P13 P13_c02.jpg scan_box=26,1510,359,2001 size=475x700 on=G03
2026-12-02 15:44:03 UTC  CROP  X01 X01_c01.jpg scan_box=885,1789,1086,1887 size=700x341 on=G03
2026-12-02 15:45:22 UTC  READINGS  places=10 letters=14 seen_sha256=b7b02dbaa9428ae64973025574948457c466a08358b76bb0a866dc54ee5083a6
2026-12-02 15:47:03 UTC  APPLY  places=10 changed=7 page_sha256=8138655fec9092958b68bd1a5ab7293aa3a45ff9e9a878ae5eed2f6be50022a1 answers_sha256=e8ea6c496ef4755f9262fadc01b85b11929bfe0efbedb2b41570a87d6cffde10 unknown_commands=0
2026-12-02 15:47:03 UTC  DONE  all conditions hold
```
