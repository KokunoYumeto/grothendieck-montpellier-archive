# How the run worked: Q157x2_86_157-2_431

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_86_157-2_431

Page: cote 157-2, scan 431. Written by tools/done.py from out/progress.log, 2026-12-03 17:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:11:12 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=15
2026-12-03 17:12:06 UTC  CROP  P01 P01_c01.jpg scan_box=728,69,937,138 size=700x231
2026-12-03 17:12:06 UTC  CROP  P03 P03_c01.jpg scan_box=580,657,890,766 size=700x246
2026-12-03 17:12:06 UTC  CROP  P03 P03_c02.jpg scan_box=1355,662,1628,753 size=700x233
2026-12-03 17:12:06 UTC  CROP  P07 P07_c01.jpg scan_box=721,1279,850,1387 size=700x586
2026-12-03 17:12:06 UTC  CROP  P09 P09_c01.jpg scan_box=803,1691,975,1786 size=700x387
2026-12-03 17:12:07 UTC  CROP  P09 P09_c02.jpg scan_box=1220,1713,1530,1788 size=700x169
2026-12-03 17:12:07 UTC  CROP  P09 P09_c03.jpg scan_box=612,1917,813,2108 size=700x665
2026-12-03 17:12:07 UTC  CROP  P09 P09_c04.jpg scan_box=841,1803,1168,2054 size=700x537
2026-12-03 17:12:07 UTC  CROP  P12 P12_c01.jpg scan_box=413,2268,534,2319 size=700x295
2026-12-03 17:12:07 UTC  CROP  P15 P15_c01.jpg scan_box=1503,2242,1593,2305 size=700x490
2026-12-03 17:13:25 UTC  READINGS  places=6 letters=6 seen_sha256=e0b7209a3ed2b34470bf63f69ff42c71156942b9d76d85f9ea287715171cb463
2026-12-03 17:14:40 UTC  APPLY  places=6 changed=6 page_sha256=58a39094c626aeaf83eb0ddb31f759009febb3569f4d3feb205632ca1c47cad8 answers_sha256=1a1cd7c6dbb6a53bc6da150d1e2f2cb7e3a809d3aa6166e652b3810507726c20 unknown_commands=0
2026-12-03 17:14:40 UTC  DONE  all conditions hold
2026-12-03 17:19:56 UTC  DONE  all conditions hold
```
