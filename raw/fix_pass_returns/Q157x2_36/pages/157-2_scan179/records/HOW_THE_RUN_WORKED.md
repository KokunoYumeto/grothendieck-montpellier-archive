# How the run worked: Q157x2_36_157-2_179

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_36_157-2_179

Page: cote 157-2, scan 179. Written by tools/done.py from out/progress.log, 2026-12-03 16:03:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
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
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:41 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=24
2026-12-03 15:32:28 UTC  CROP  P01 P01_c01.jpg scan_box=704,19,804,85 size=700x462
2026-12-03 15:32:28 UTC  CROP  P02 P02_c01.jpg scan_box=967,57,1522,131 size=700x93
2026-12-03 15:32:28 UTC  CROP  P03 P03_c01.jpg scan_box=659,96,896,176 size=700x236
2026-12-03 15:32:29 UTC  CROP  P04 P04_c01.jpg scan_box=977,87,1568,163 size=700x90
2026-12-03 15:32:29 UTC  CROP  P05 P05_c01.jpg scan_box=486,191,1001,312 size=700x164
2026-12-03 15:32:29 UTC  CROP  P14 P14_c01.jpg scan_box=605,997,944,1093 size=700x198
2026-12-03 15:32:30 UTC  CROP  P16 P16_c01.jpg scan_box=673,1229,1086,1350 size=700x205
2026-12-03 15:32:30 UTC  CROP  P17 P17_c01.jpg scan_box=542,1642,659,1740 size=700x586
2026-12-03 15:32:30 UTC  CROP  P17 P17_c02.jpg scan_box=1050,1714,1269,1807 size=700x297
2026-12-03 15:32:30 UTC  CROP  P24 P24_c01.jpg scan_box=700,2270,823,2340 size=700x398
2026-12-03 15:32:31 UTC  CROP  P25 P25_c01.jpg scan_box=11,7,271,423 size=438x700 on=page.jpg
2026-12-03 15:33:35 UTC  READINGS  places=10 letters=10 seen_sha256=9e1ce602f6d214953da4357c8318d25d4236281bba3a3bdad28c219d474cba74
2026-12-03 15:35:01 UTC  CROP  P23 P23_c01.jpg scan_box=809,2180,880,2272 size=540x700
2026-12-03 15:36:11 UTC  APPLY  places=10 changed=6 page_sha256=1a23039770b23b95dc2a7f10bbe0d3052516a64a3a6d08521d6edb1b87611853 answers_sha256=2a91369e3e507705cc8cf1169321fa9bc7c76c1301dd601c2a79102b72904960 unknown_commands=0
2026-12-03 15:36:11 UTC  DONE  all conditions hold
2026-12-03 16:03:12 UTC  DONE  all conditions hold
```
