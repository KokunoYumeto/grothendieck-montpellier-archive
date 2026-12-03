# How the run worked: Q157x5_71_157-5_356

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_71_157-5_356

Page: cote 157-5, scan 356. Written by tools/done.py from out/progress.log, 2026-12-03 18:16:56 UTC.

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
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:13:33 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=11
2026-12-03 18:14:14 UTC  CROP  P02 P02_c01.jpg scan_box=1226,271,1352,339 size=700x378
2026-12-03 18:14:14 UTC  CROP  P04 P04_c01.jpg scan_box=852,377,977,443 size=700x370
2026-12-03 18:14:14 UTC  CROP  P06 P06_c01.jpg scan_box=227,958,439,1062 size=700x343
2026-12-03 18:14:15 UTC  CROP  P07 P07_c01.jpg scan_box=1375,881,1538,986 size=700x451
2026-12-03 18:14:15 UTC  CROP  P09 P09_c01.jpg scan_box=596,996,1023,1143 size=700x241
2026-12-03 18:14:15 UTC  CROP  P10 P10_c01.jpg scan_box=259,1184,523,1276 size=700x244
2026-12-03 18:14:15 UTC  CROP  P11 P11_c01.jpg scan_box=980,1434,1206,1555 size=700x375
2026-12-03 18:14:15 UTC  CROP  P11 P11_c02.jpg scan_box=938,1865,1153,1986 size=700x394
2026-12-03 18:14:15 UTC  CROP  P11 P11_c03.jpg scan_box=329,1990,567,2190 size=700x588
2026-12-03 18:15:17 UTC  CROP  P11 P11_c04.jpg scan_box=1297,2205,1676,2340 size=700x249
2026-12-03 18:15:46 UTC  READINGS  places=7 letters=7 seen_sha256=5b04520aafbb97f38ab29450fb1f76608c56426013cadb1c76d6bae026056db9
2026-12-03 18:16:56 UTC  APPLY  places=7 changed=6 page_sha256=55cd482a6602b6b6e9af7761419a1e7af6e178e78eb3b2accd191599d0b7e4f3 answers_sha256=3a47039735e70f5ff688a54831f4a93e6e23df5937c980e7bd1f5f4325554ef2 unknown_commands=0
2026-12-03 18:16:56 UTC  DONE  all conditions hold
```
