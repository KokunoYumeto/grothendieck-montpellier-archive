# How the run worked: Q157x2_46_157-2_229

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_46_157-2_229

Page: cote 157-2, scan 229. Written by tools/done.py from out/progress.log, 2026-12-03 17:05:30 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:59:18 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=19
2026-12-03 17:00:08 UTC  CROP  P01 P01_c01.jpg scan_box=356,93,545,188 size=700x352
2026-12-03 17:00:08 UTC  CROP  P03 P03_c01.jpg scan_box=848,155,909,229 size=577x700
2026-12-03 17:00:08 UTC  CROP  P16 P16_c01.jpg scan_box=1010,1229,1083,1327 size=521x700
2026-12-03 17:00:08 UTC  CROP  P19 P19_c01.jpg scan_box=602,1761,933,2149 size=597x700
2026-12-03 17:00:08 UTC  CROP  P20 P20_c01.jpg scan_box=1021,1443,1659,1680 size=700x260 on=G05
2026-12-03 17:00:09 UTC  CROP  P20 P20_c02.jpg scan_box=1246,1655,1656,1909 size=700x434 on=G05
2026-12-03 17:01:36 UTC  CROP  P07 P07_c01.jpg scan_box=1413,385,1660,445 size=700x170
2026-12-03 17:01:36 UTC  CROP  P19 P19_c02.jpg scan_box=541,1662,677,1741 size=700x407
2026-12-03 17:03:01 UTC  READINGS  places=6 letters=6 seen_sha256=f9afdf840f722d3039d99ec267a4f5871d4ffcd3462a17664b0e20e6ae301785
2026-12-03 17:05:30 UTC  APPLY  places=6 changed=5 page_sha256=06025460c40727dda3793c6f406846f7430dcbc24226fd5de636d5e82949a6f7 answers_sha256=2b744cf1f3c9546b8f88f7ce4a78af8842009e6f88d38669185a2745037ef686 unknown_commands=0
2026-12-03 17:05:30 UTC  DONE  all conditions hold
```
