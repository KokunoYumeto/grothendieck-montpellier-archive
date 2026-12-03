# How the run worked: Q157x4_37_157-4_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_37_157-4_186

Page: cote 157-4, scan 186. Written by tools/done.py from out/progress.log, 2026-12-03 19:29:01 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 19:10:15 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=27
2026-12-03 19:11:00 UTC  CROP  P01 P01_c01.jpg scan_box=895,57,1284,149 size=700x166
2026-12-03 19:11:00 UTC  CROP  P02 P02_c01.jpg scan_box=440,181,694,246 size=700x179
2026-12-03 19:11:00 UTC  CROP  P03 P03_c01.jpg scan_box=737,160,797,231 size=592x700
2026-12-03 19:11:00 UTC  CROP  P04 P04_c01.jpg scan_box=841,248,1006,306 size=700x246
2026-12-03 19:11:01 UTC  CROP  P09 P09_c01.jpg scan_box=492,907,667,1025 size=700x472
2026-12-03 19:11:01 UTC  CROP  P11 P11_c01.jpg scan_box=349,1059,676,1160 size=700x216
2026-12-03 19:11:01 UTC  CROP  P21 P21_c01.jpg scan_box=489,1650,738,1760 size=700x309
2026-12-03 19:11:01 UTC  CROP  P21 P21_c02.jpg scan_box=937,1644,1168,1736 size=700x279
2026-12-03 19:11:01 UTC  CROP  P23 P23_c01.jpg scan_box=1306,1973,1452,2102 size=700x618
2026-12-03 19:11:01 UTC  CROP  P23 P23_c02.jpg scan_box=1159,1993,1301,2088 size=700x468
2026-12-03 19:11:47 UTC  READINGS  places=8 letters=8 seen_sha256=c11fd753bf515d935520b70a7d156bac8bfbf4c631fe4330358570456948cce7
2026-12-03 19:12:35 UTC  CROP  X01 X01_c01.jpg scan_box=950,1295,1109,1395 size=700x440 on=G02
2026-12-03 19:12:35 UTC  CROP  X02 X02_c01.jpg scan_box=986,623,1354,712 size=700x169 on=G02
2026-12-03 19:14:18 UTC  APPLY  places=8 changed=5 page_sha256=734e495e4bb11b3db7e2a984e7d5847f6c0015941224c58725c62c9fb05523af answers_sha256=c352d9af00eb1f63b5dde6f9461563032ea5094e5ce53588bfce3f4c7d6719ac unknown_commands=0
2026-12-03 19:14:18 UTC  DONE  all conditions hold
2026-12-03 19:29:01 UTC  DONE  all conditions hold
```
