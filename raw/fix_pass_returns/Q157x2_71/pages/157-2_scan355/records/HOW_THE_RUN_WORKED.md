# How the run worked: Q157x2_71_157-2_355

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_71_157-2_355

Page: cote 157-2, scan 355. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:15 UTC.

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
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:56 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=12
2026-12-03 15:46:52 UTC  CROP  P02 P02_c01.jpg scan_box=239,259,352,330 size=700x440
2026-12-03 15:46:52 UTC  CROP  P03 P03_c01.jpg scan_box=520,232,727,317 size=700x287
2026-12-03 15:46:53 UTC  CROP  P07 P07_c01.jpg scan_box=394,936,759,1023 size=700x167
2026-12-03 15:46:54 UTC  CROP  P08 P08_c01.jpg scan_box=700,1018,1019,1106 size=700x193
2026-12-03 15:46:54 UTC  CROP  P09 P09_c01.jpg scan_box=661,1438,764,1517 size=700x537
2026-12-03 15:46:55 UTC  CROP  P09 P09_c02.jpg scan_box=1245,1403,1353,1490 size=700x564
2026-12-03 15:46:56 UTC  CROP  P11 P11_c01.jpg scan_box=1163,1961,1400,2070 size=700x322
2026-12-03 15:46:56 UTC  CROP  P12 P12_c01.jpg scan_box=1103,2170,1234,2248 size=700x417
2026-12-03 15:46:57 UTC  CROP  P12 P12_c02.jpg scan_box=1391,2177,1503,2258 size=700x506
2026-12-03 15:47:41 UTC  CROP  X01 X01_c01.jpg scan_box=757,672,947,752 size=700x295 on=G02
2026-12-03 15:48:01 UTC  READINGS  places=7 letters=7 seen_sha256=3a6596a45f852bb5c3aa1baec0d88fe41d5f7d47c24c6d596d976da59ceebd73
2026-12-03 15:49:48 UTC  APPLY  places=7 changed=7 page_sha256=988ddaa44dfdc0e6e66be55624c57d704b57640fffc6e2bb56bae17c8a940a4b answers_sha256=e3a77e01573adc1f0aea47b3c76e6c9ff6bd277e1e91ab02a328ba2cdd7b4209 unknown_commands=0
2026-12-03 15:49:48 UTC  DONE  all conditions hold
2026-12-03 16:02:40 UTC  APPLY  places=7 changed=7 page_sha256=988ddaa44dfdc0e6e66be55624c57d704b57640fffc6e2bb56bae17c8a940a4b answers_sha256=12ef01e2f2f6ad69e92edc4d02186a4a38e7134248e18a5097e319f2658147b5 unknown_commands=0
2026-12-03 16:02:40 UTC  DONE  all conditions hold
2026-12-03 16:03:15 UTC  DONE  all conditions hold
```
