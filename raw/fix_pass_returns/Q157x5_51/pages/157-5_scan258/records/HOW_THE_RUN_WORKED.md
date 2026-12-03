# How the run worked: Q157x5_51_157-5_258

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_51_157-5_258

Page: cote 157-5, scan 258. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:39 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=22
2026-12-03 15:53:29 UTC  CROP  P01 P01_c01.jpg scan_box=215,54,446,140 size=700x261
2026-12-03 15:53:29 UTC  CROP  P02 P02_c01.jpg scan_box=512,54,620,132 size=700x506
2026-12-03 15:53:29 UTC  CROP  P04 P04_c01.jpg scan_box=912,128,1015,208 size=700x544
2026-12-03 15:53:29 UTC  CROP  P07 P07_c01.jpg scan_box=998,291,1115,390 size=700x592
2026-12-03 15:53:30 UTC  CROP  P10 P10_c01.jpg scan_box=1533,656,1630,749 size=700x671
2026-12-03 15:53:30 UTC  CROP  P12 P12_c01.jpg scan_box=369,1007,610,1100 size=700x270
2026-12-03 15:53:30 UTC  CROP  P14 P14_c01.jpg scan_box=788,1235,937,1372 size=700x644
2026-12-03 15:53:30 UTC  CROP  P15 P15_c01.jpg scan_box=767,1339,1170,1446 size=700x186
2026-12-03 15:53:30 UTC  CROP  P18 P18_c01.jpg scan_box=1027,1430,1247,1506 size=700x242
2026-12-03 15:53:31 UTC  CROP  P19 P19_c01.jpg scan_box=975,1478,1274,1631 size=700x358
2026-12-03 15:53:31 UTC  CROP  P19 P19_c02.jpg scan_box=1312,1468,1653,1698 size=700x472
2026-12-03 15:53:31 UTC  CROP  P20 P20_c01.jpg scan_box=696,1621,1119,1799 size=700x295
2026-12-03 15:53:31 UTC  CROP  P20 P20_c02.jpg scan_box=1079,1655,1464,1864 size=700x380
2026-12-03 15:54:46 UTC  READINGS  places=11 letters=11 seen_sha256=9c56bfbe2208d121786b40c2fa2d08c431198e5d6d778c2e8357c14a533f0acd
2026-12-03 15:56:04 UTC  CROP  P20 P20_c03.jpg scan_box=848,1617,971,1704 size=700x495
2026-12-03 15:58:02 UTC  APPLY  places=11 changed=9 page_sha256=aea581c72eea0863afacae50a183479df0557d66299efc53fb53583ef6294e4c answers_sha256=6781b31bdac103c0acd7f2dbe924caf3baaabddfa285a3ecaf22378dfe05e2cf unknown_commands=0
2026-12-03 15:58:02 UTC  DONE  all conditions hold
```
