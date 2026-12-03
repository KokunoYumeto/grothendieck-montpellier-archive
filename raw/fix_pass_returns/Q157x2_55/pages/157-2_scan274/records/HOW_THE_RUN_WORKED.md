# How the run worked: Q157x2_55_157-2_274

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_55_157-2_274

Page: cote 157-2, scan 274. Written by tools/done.py from out/progress.log, 2026-12-03 18:17:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:14:17 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=24
2026-12-03 18:14:51 UTC  CROP  P07 P07_c01.jpg scan_box=1194,541,1318,603 size=700x350
2026-12-03 18:14:51 UTC  CROP  P15 P15_c01.jpg scan_box=402,1082,661,1188 size=700x286
2026-12-03 18:14:51 UTC  CROP  P17 P17_c01.jpg scan_box=1110,1137,1171,1205 size=628x700
2026-12-03 18:14:51 UTC  CROP  P20 P20_c01.jpg scan_box=405,1621,488,1739 size=492x700
2026-12-03 18:14:52 UTC  CROP  P21 P21_c01.jpg scan_box=1005,1601,1102,1683 size=700x592
2026-12-03 18:14:52 UTC  CROP  P22 P22_c01.jpg scan_box=1438,1597,1524,1668 size=700x578
2026-12-03 18:14:52 UTC  CROP  P23 P23_c01.jpg scan_box=631,1873,1046,1975 size=700x172
2026-12-03 18:14:52 UTC  CROP  P01 P01_c01.jpg scan_box=257,100,572,188 size=700x196
2026-12-03 18:14:52 UTC  CROP  P02 P02_c01.jpg scan_box=511,186,783,275 size=700x229
2026-12-03 18:14:53 UTC  CROP  P11 P11_c01.jpg scan_box=500,801,785,879 size=700x192
2026-12-03 18:15:46 UTC  CROP  P25 P25_c01.jpg scan_box=28,1492,212,1677 size=696x700 on=page.jpg
2026-12-03 18:15:46 UTC  CROP  P25 P25_c02.jpg scan_box=24,2204,192,2337 size=700x554 on=page.jpg
2026-12-03 18:16:08 UTC  READINGS  places=8 letters=8 seen_sha256=8eb9ec8c5424f91c658ea7f0af88effa88570a2b86794d0afd7878120ad445f5
2026-12-03 18:17:54 UTC  APPLY  places=8 changed=5 page_sha256=064f5c7b9fe86c7507f748fac87d1b87c5f07af496a5a9662224f56030a9a79f answers_sha256=083bcc92fbe726c785f6a58233bce62f0363060a48288adba547b8ca8286d094 unknown_commands=0
2026-12-03 18:17:54 UTC  DONE  all conditions hold
```
