# How the run worked: Q157x4_61_157-4_305

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_61_157-4_305

Page: cote 157-4, scan 305. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:27:52 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=24
2026-12-03 18:28:46 UTC  CROP  P03 P03_c01.jpg scan_box=665,293,856,379 size=700x315
2026-12-03 18:28:46 UTC  CROP  P03 P03_c02.jpg scan_box=1356,303,1519,375 size=700x309
2026-12-03 18:28:46 UTC  CROP  P04 P04_c01.jpg scan_box=320,372,670,443 size=700x142
2026-12-03 18:28:46 UTC  CROP  P09 P09_c01.jpg scan_box=267,1050,456,1127 size=700x285
2026-12-03 18:28:46 UTC  CROP  P17 P17_c01.jpg scan_box=431,1566,651,1695 size=700x410
2026-12-03 18:28:46 UTC  CROP  P18 P18_c01.jpg scan_box=675,1511,1329,1685 size=700x186
2026-12-03 18:28:47 UTC  CROP  P19 P19_c01.jpg scan_box=810,1603,1543,1729 size=700x120
2026-12-03 18:28:47 UTC  CROP  P21 P21_c01.jpg scan_box=273,1988,718,2060 size=700x113
2026-12-03 18:28:47 UTC  CROP  P23 P23_c01.jpg scan_box=309,2245,662,2331 size=700x171
2026-12-03 18:28:47 UTC  CROP  P25 P25_c01.jpg scan_box=8,68,356,624 size=438x700 on=page.jpg
2026-12-03 18:29:22 UTC  CROP  P25 P25_c02.jpg scan_box=8,40,404,604 size=491x700 on=page.jpg
2026-12-03 18:29:45 UTC  READINGS  places=9 letters=9 seen_sha256=6e846aae7c727f9d7f6163a9c8d935faa2d07157af1a5d6f8634c0d2e905fc45
2026-12-03 18:30:53 UTC  CROP  X01 X01_c01.jpg scan_box=1196,225,1336,304 size=700x395 on=G01
2026-12-03 18:32:07 UTC  APPLY  places=9 changed=4 page_sha256=bf0957c46927869bf8ff08007a831c751707434e7f1f9fba273736ae9ba47343 answers_sha256=13b21ccaf6f2c936197e212e0d3c5df6732fc5b8fb05231bac945ba60fd11fa6 unknown_commands=0
2026-12-03 18:32:07 UTC  DONE  all conditions hold
2026-12-03 18:42:24 UTC  DONE  all conditions hold
```
