# How the run worked: Q157x5_89_157-5_446

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_89_157-5_446

Page: cote 157-5, scan 446. Written by tools/done.py from out/progress.log, 2026-12-03 17:06:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:58:20 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-03 16:59:30 UTC  CROP  P01 P01_c01.jpg scan_box=832,52,1006,123 size=700x286
2026-12-03 16:59:30 UTC  CROP  P03 P03_c01.jpg scan_box=771,346,912,430 size=700x417
2026-12-03 16:59:30 UTC  CROP  P04 P04_c01.jpg scan_box=786,554,920,626 size=700x376
2026-12-03 16:59:30 UTC  CROP  P06 P06_c01.jpg scan_box=1145,1158,1656,1366 size=700x285
2026-12-03 16:59:31 UTC  CROP  P08 P08_c01.jpg scan_box=208,1319,757,1504 size=700x236
2026-12-03 16:59:31 UTC  CROP  P09 P09_c01.jpg scan_box=799,1379,1654,1554 size=700x143
2026-12-03 16:59:31 UTC  CROP  P10 P10_c01.jpg scan_box=538,1526,1335,1630 size=700x91 on=G04
2026-12-03 16:59:31 UTC  CROP  P14 P14_c01.jpg scan_box=505,2060,745,2157 size=700x283
2026-12-03 16:59:31 UTC  CROP  P15 P15_c01.jpg scan_box=502,2126,1238,2247 size=700x115
2026-12-03 16:59:32 UTC  CROP  P17 P17_c01.jpg scan_box=754,804,1245,1084 size=700x399 on=G02
2026-12-03 16:59:32 UTC  CROP  P17 P17_c02.jpg scan_box=1214,756,1669,1064 size=700x474 on=G02
2026-12-03 17:01:07 UTC  CROP  P08 P08_c02.jpg scan_box=1180,1291,1596,1422 size=700x220
2026-12-03 17:01:36 UTC  READINGS  places=10 letters=10 seen_sha256=41941ed65576708a7b4f55fe144beb9b5f5fb8eb151cba7e734f8f9cfb477f8e
2026-12-03 17:05:31 UTC  CROP  X01 X01_c01.jpg scan_box=724,1598,879,1682 size=700x379 on=G04
2026-12-03 17:06:26 UTC  APPLY  places=10 changed=7 page_sha256=d5f30b4f23cdf657ad62f058e635ed1f8bebe15916b923b913c5420a1f52e06a answers_sha256=1e745c72262898ad0b4bea15de52a69c0c58dd8117c198bb6002b38e1372a252 unknown_commands=0
2026-12-03 17:06:26 UTC  DONE  all conditions hold
```
