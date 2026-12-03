# How the run worked: Q57_32_57_229

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_32_57_229

Page: cote 57, scan 229. Written by tools/done.py from out/progress.log, 2026-12-03 18:17:39 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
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
2026-12-03 18:14:22 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=24
2026-12-03 18:15:07 UTC  CROP  P01 P01_c01.jpg scan_box=913,330,1000,388 size=700x467
2026-12-03 18:15:07 UTC  CROP  P07 P07_c01.jpg scan_box=1191,615,1342,682 size=700x311
2026-12-03 18:15:08 UTC  CROP  P10 P10_c01.jpg scan_box=970,816,1070,895 size=700x553
2026-12-03 18:15:08 UTC  CROP  P10 P10_c02.jpg scan_box=1062,814,1193,900 size=700x460
2026-12-03 18:15:08 UTC  CROP  P12 P12_c01.jpg scan_box=1445,900,1541,959 size=700x430
2026-12-03 18:15:08 UTC  CROP  P14 P14_c01.jpg scan_box=268,1220,502,1271 size=700x153
2026-12-03 18:15:08 UTC  CROP  P18 P18_c01.jpg scan_box=1166,1597,1419,1647 size=700x138
2026-12-03 18:15:08 UTC  CROP  P19 P19_c01.jpg scan_box=732,1652,796,1707 size=700x602
2026-12-03 18:15:09 UTC  CROP  P20 P20_c01.jpg scan_box=1051,1746,1576,1810 size=700x85
2026-12-03 18:15:09 UTC  CROP  P24 P24_c01.jpg scan_box=460,1881,537,1963 size=657x700
2026-12-03 18:16:21 UTC  READINGS  places=9 letters=17 seen_sha256=6c2ab7b61a133d50de7cad871473f3e116d12a5cdac6c453cfdb730eeb7db1da
2026-12-03 18:17:39 UTC  APPLY  places=9 changed=5 page_sha256=3f514e11c3797536a65f4bdcc2573a671ba38a454ade5a04541bdba06a0425ea answers_sha256=d1410d383a422bd4a32ae310a50846c925f353a034ff331d72a584b01bfd875a unknown_commands=0
2026-12-03 18:17:39 UTC  DONE  all conditions hold
```
