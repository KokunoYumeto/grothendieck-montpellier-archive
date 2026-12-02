# How the run worked: Q12s_03_12_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_03_12_042

Page: cote 12, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 16:31:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:00 UTC  PLACES  places=6 pictures=6 his=0 placed_by_map=8
2026-12-02 16:02:43 UTC  CROP  P01 P01_c01.jpg scan_box=327,166,491,267 size=700x431
2026-12-02 16:02:44 UTC  CROP  P03 P03_c01.jpg scan_box=551,654,786,762 size=700x322
2026-12-02 16:02:44 UTC  CROP  P03 P03_c02.jpg scan_box=1122,618,1553,743 size=700x203
2026-12-02 16:02:45 UTC  CROP  P04 P04_c01.jpg scan_box=841,1020,1154,1121 size=700x226
2026-12-02 16:02:45 UTC  CROP  P04 P04_c02.jpg scan_box=1353,1010,1652,1114 size=700x243
2026-12-02 16:02:45 UTC  CROP  P05 P05_c01.jpg scan_box=891,1238,1383,1303 size=700x92
2026-12-02 16:02:46 UTC  CROP  P08 P08_c01.jpg scan_box=383,1951,544,2017 size=700x287
2026-12-02 16:02:46 UTC  CROP  X01 X01_c01.jpg scan_box=1100,2047,1601,2144 size=700x136 on=G06
2026-12-02 16:02:47 UTC  CROP  P03 P03_c03.jpg scan_box=805,576,975,655 size=700x325
2026-12-02 16:04:35 UTC  READINGS  places=6 letters=7 seen_sha256=b2c02104af988080a363e8118757171b6e80509b6c7346086a820e4239c222b2
2026-12-02 16:25:37 UTC  APPLY  places=6 changed=3 page_sha256=6b9e4a89cc898fd67a939a3cd16373dc2b46ae0de3d4634a855afeb810f47f56 answers_sha256=b0ed7895e4f9b788021ac783ccf70ea8ac919ace38d3ef6e34675adeff8dc5a2 unknown_commands=0
2026-12-02 16:25:37 UTC  DONE  all conditions hold
2026-12-02 16:31:55 UTC  DONE  all conditions hold
```
