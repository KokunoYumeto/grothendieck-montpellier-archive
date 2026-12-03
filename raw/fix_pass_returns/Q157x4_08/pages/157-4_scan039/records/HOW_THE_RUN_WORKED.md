# How the run worked: Q157x4_08_157-4_039

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_08_157-4_039

Page: cote 157-4, scan 39. Written by tools/done.py from out/progress.log, 2026-12-03 17:30:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X02 (none (G03 x1.00)).

## The log

```
2026-12-03 17:16:17 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=11
2026-12-03 17:16:52 UTC  CROP  P01 P01_c01.jpg scan_box=943,40,1056,126 size=700x533
2026-12-03 17:16:52 UTC  CROP  P02 P02_c01.jpg scan_box=1002,180,1211,262 size=700x275
2026-12-03 17:16:52 UTC  CROP  P05 P05_c01.jpg scan_box=507,843,750,965 size=700x351
2026-12-03 17:16:52 UTC  CROP  P08 P08_c01.jpg scan_box=1064,1309,1128,1385 size=589x700
2026-12-03 17:16:52 UTC  CROP  P09 P09_c01.jpg scan_box=1181,1835,1485,1932 size=700x223
2026-12-03 17:16:53 UTC  CROP  P10 P10_c01.jpg scan_box=1130,1959,1344,2038 size=700x258
2026-12-03 17:16:53 UTC  CROP  P11 P11_c01.jpg scan_box=226,2072,495,2161 size=700x232
2026-12-03 17:16:53 UTC  CROP  P12 P12_c01.jpg scan_box=15,1235,447,1646 size=700x666 on=page.jpg
2026-12-03 17:16:53 UTC  CROP  P12 P12_c02.jpg scan_box=362,984,818,1371 size=700x594 on=page.jpg
2026-12-03 17:17:22 UTC  CROP  P12 P12_c03.jpg scan_box=235,1060,666,1415 size=700x577 on=page.jpg
2026-12-03 17:18:02 UTC  READINGS  places=8 letters=8 seen_sha256=72cf8856fe067b161fc3cc677456872117068c9f364e47fba02bb940bce812b8
2026-12-03 17:18:52 UTC  CROP  X01 X01_c01.jpg scan_box=612,1258,701,1317 size=700x464 on=G03
2026-12-03 17:20:07 UTC  APPLY  places=8 changed=9 page_sha256=a08a9588274a03eeba3c4eb950da4206e52b7b96db89c0624588670679caaa00 answers_sha256=6852446fbcebda7f98ef57502eb76b07e1f2e019e0141b54307a29db96901ad7 unknown_commands=0
2026-12-03 17:20:07 UTC  DONE  all conditions hold
2026-12-03 17:30:39 UTC  DONE  all conditions hold
```
