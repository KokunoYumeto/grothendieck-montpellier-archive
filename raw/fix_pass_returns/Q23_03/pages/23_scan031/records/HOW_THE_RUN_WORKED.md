# How the run worked: Q23_03_23_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_03_23_031

Page: cote 23, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 12:44:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:29:44 UTC  PLACES  places=12 pictures=6 his=0 placed_by_map=20
2026-12-02 12:31:00 UTC  CROP  P01 P01_c01.jpg scan_box=459,94,632,165 size=700x287
2026-12-02 12:31:01 UTC  CROP  P02 P02_c01.jpg scan_box=943,204,1102,284 size=700x352
2026-12-02 12:31:01 UTC  CROP  P03 P03_c01.jpg scan_box=1114,215,1251,283 size=700x347
2026-12-02 12:31:01 UTC  CROP  P05 P05_c01.jpg scan_box=1155,319,1371,383 size=700x207
2026-12-02 12:31:01 UTC  CROP  P06 P06_c01.jpg scan_box=1260,248,1736,383 size=700x199
2026-12-02 12:31:01 UTC  CROP  P07 P07_c01.jpg scan_box=503,479,723,551 size=700x229
2026-12-02 12:31:02 UTC  CROP  P08 P08_c01.jpg scan_box=1007,662,1198,752 size=700x330
2026-12-02 12:31:02 UTC  CROP  P10 P10_c01.jpg scan_box=661,890,1002,972 size=700x168
2026-12-02 12:31:02 UTC  CROP  P16 P16_c01.jpg scan_box=1363,1370,1544,1456 size=700x333
2026-12-02 12:31:02 UTC  CROP  P17 P17_c01.jpg scan_box=1227,1487,1460,1552 size=700x195
2026-12-02 12:31:02 UTC  CROP  P19 P19_c01.jpg scan_box=1238,1928,1406,2000 size=700x300
2026-12-02 12:31:02 UTC  CROP  P20 P20_c01.jpg scan_box=405,2046,759,2155 size=700x216
2026-12-02 12:31:59 UTC  CROP  P20 P20_c02.jpg scan_box=632,2052,1211,2171 size=700x144
2026-12-02 12:32:00 UTC  CROP  P18 P18_c01.jpg scan_box=880,1908,1016,2004 size=700x494 on=G06
2026-12-02 12:32:49 UTC  READINGS  places=12 letters=24 seen_sha256=a24fcb31ee1ecb3763f1731538155ebca20333332b5e2943468d5679807c9557
2026-12-02 12:33:38 UTC  CROP  P17 P17_c02.jpg scan_box=865,1521,962,1564 size=700x310
2026-12-02 12:34:33 UTC  APPLY  places=12 changed=2 page_sha256=b338890f126c019813205d8b93d41ec97cb326aa1f8e5b06cd7c6e9e5d5f57e4 answers_sha256=abfaa4a5b2d32f4de3f07770563d71adfcca4346647be0a60dc256e92d97a0f8 unknown_commands=2
2026-12-02 12:34:33 UTC  DONE  all conditions hold
2026-12-02 12:35:13 UTC  APPLY  places=12 changed=2 page_sha256=ccdd8f9667690ac195453a7466a9cd38532235c9589a708f9a1fd198d271ca76 answers_sha256=d7d95162ec7b9af25da26a8e9da8d8b67f4c934defeeb192067cc13ba649cd74 unknown_commands=0
2026-12-02 12:35:13 UTC  DONE  all conditions hold
2026-12-02 12:44:04 UTC  DONE  all conditions hold
```
