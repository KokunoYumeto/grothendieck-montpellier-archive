# How the run worked: Q157x4_61_157-4_308

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_61_157-4_308

Page: cote 157-4, scan 308. Written by tools/done.py from out/progress.log, 2026-12-03 18:42:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:37:20 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=18
2026-12-03 18:37:35 UTC  CROP  P01 P01_c01.jpg scan_box=696,70,1286,187 size=700x139
2026-12-03 18:37:36 UTC  CROP  P02 P02_c01.jpg scan_box=962,167,1203,236 size=700x200
2026-12-03 18:37:36 UTC  CROP  P07 P07_c01.jpg scan_box=853,492,957,567 size=700x505
2026-12-03 18:37:36 UTC  CROP  P08 P08_c01.jpg scan_box=253,637,621,736 size=700x188
2026-12-03 18:37:36 UTC  CROP  P09 P09_c01.jpg scan_box=1540,598,1617,689 size=592x700
2026-12-03 18:37:36 UTC  CROP  P13 P13_c01.jpg scan_box=1371,1219,1643,1313 size=700x242
2026-12-03 18:37:36 UTC  CROP  P13 P13_c02.jpg scan_box=271,1397,617,1497 size=700x202
2026-12-03 18:37:36 UTC  CROP  P14 P14_c01.jpg scan_box=376,1974,670,2082 size=700x257
2026-12-03 18:37:37 UTC  CROP  P16 P16_c01.jpg scan_box=794,2036,973,2144 size=700x422
2026-12-03 18:37:37 UTC  CROP  P16 P16_c02.jpg scan_box=982,2023,1213,2140 size=700x355
2026-12-03 18:37:37 UTC  CROP  P17 P17_c01.jpg scan_box=1318,2005,1662,2106 size=700x206
2026-12-03 18:37:37 UTC  CROP  P18 P18_c01.jpg scan_box=252,2193,1081,2304 size=700x94
2026-12-03 18:38:46 UTC  CROP  P18 P18_c02.jpg scan_box=690,2142,941,2215 size=700x204
2026-12-03 18:39:19 UTC  READINGS  places=10 letters=10 seen_sha256=c652916e02c4112c2e8255d01f2a476b4cff09d48fd3a2bc32d1ab4752a2073b
2026-12-03 18:41:54 UTC  APPLY  places=10 changed=6 page_sha256=0a4c1b52031811771aad85af66cc3df677fbfe9c75dbf3872ccc21ff22dcddf7 answers_sha256=329ca4b1290a01824c3d62f41fc96553a76f8c7ba2c2f9ccec18ac6238afa6a2 unknown_commands=0
2026-12-03 18:41:54 UTC  DONE  all conditions hold
2026-12-03 18:42:24 UTC  DONE  all conditions hold
```
