# How the run worked: Q57_18_57_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_18_57_089

Page: cote 57, scan 89. Written by tools/done.py from out/progress.log, 2026-12-03 14:37:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:31:17 UTC  PLACES  places=9 pictures=2 his=0 placed_by_map=9
2026-12-03 14:32:00 UTC  CROP  P01 P01_c01.jpg scan_box=1030,83,1117,136 size=700x426
2026-12-03 14:32:00 UTC  CROP  P02 P02_c01.jpg scan_box=1127,83,1191,157 size=605x700
2026-12-03 14:32:01 UTC  CROP  P03 P03_c01.jpg scan_box=1310,83,1458,166 size=700x393
2026-12-03 14:32:01 UTC  CROP  P05 P05_c01.jpg scan_box=267,350,425,427 size=700x341
2026-12-03 14:32:01 UTC  CROP  P07 P07_c01.jpg scan_box=256,523,363,592 size=700x451
2026-12-03 14:32:01 UTC  CROP  P08 P08_c01.jpg scan_box=909,486,1152,604 size=700x340
2026-12-03 14:32:01 UTC  CROP  P08 P08_c02.jpg scan_box=1451,492,1711,624 size=700x355
2026-12-03 14:32:01 UTC  CROP  P09 P09_c01.jpg scan_box=255,609,388,712 size=700x542
2026-12-03 14:32:02 UTC  CROP  P10 P10_c01.jpg scan_box=239,753,342,879 size=572x700 on=page.jpg
2026-12-03 14:32:02 UTC  CROP  X01 X01_c01.jpg scan_box=1595,191,1707,249 size=700x362 on=G01
2026-12-03 14:33:11 UTC  READINGS  places=9 letters=16 seen_sha256=3db4fa90cf31202c0daba44fa0d471edd9756601db42ec0c7b3ed2483bfdfeae
2026-12-03 14:33:39 UTC  CROP  P08 P08_c03.jpg scan_box=1613,512,1710,607 size=700x686
2026-12-03 14:34:36 UTC  APPLY  places=9 changed=6 page_sha256=e29d52c397e3149e640cb97ff63364c7f75380616fb0f9b6204747008154396a answers_sha256=97c7b02ac2b98cf78787d527f6ec396ba0f22889de0e7a27ebe6f269d5783e53 unknown_commands=0
2026-12-03 14:34:36 UTC  DONE  all conditions hold
2026-12-03 14:37:52 UTC  DONE  all conditions hold
```
