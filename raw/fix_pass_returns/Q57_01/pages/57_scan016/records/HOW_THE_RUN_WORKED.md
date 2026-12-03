# How the run worked: Q57_01_57_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_01_57_016

Page: cote 57, scan 16. Written by tools/done.py from out/progress.log, 2026-12-03 15:31:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 5 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:24:47 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=17
2026-12-03 15:26:10 UTC  CROP  P01 P01_c01.jpg scan_box=279,259,364,348 size=669x700
2026-12-03 15:26:10 UTC  CROP  P02 P02_c01.jpg scan_box=530,185,638,287 size=700x661
2026-12-03 15:26:10 UTC  CROP  P03 P03_c01.jpg scan_box=955,201,1068,260 size=700x365
2026-12-03 15:26:10 UTC  CROP  P05 P05_c01.jpg scan_box=1159,254,1591,345 size=700x147
2026-12-03 15:26:11 UTC  CROP  P06 P06_c01.jpg scan_box=1107,302,1355,419 size=700x330
2026-12-03 15:26:11 UTC  CROP  P07 P07_c01.jpg scan_box=782,418,1094,508 size=700x202
2026-12-03 15:26:11 UTC  CROP  P07 P07_c02.jpg scan_box=1077,411,1585,494 size=700x114
2026-12-03 15:26:11 UTC  CROP  P10 P10_c01.jpg scan_box=1097,566,1582,668 size=700x147
2026-12-03 15:26:12 UTC  CROP  P11 P11_c01.jpg scan_box=993,868,1240,951 size=700x235 on=G03
2026-12-03 15:26:12 UTC  CROP  P13 P13_c01.jpg scan_box=65,477,122,528 size=700x626
2026-12-03 15:26:12 UTC  CROP  P14 P14_c01.jpg scan_box=68,539,199,591 size=700x278
2026-12-03 15:26:12 UTC  CROP  P15 P15_c01.jpg scan_box=103,574,672,733 size=700x196 on=page.jpg
2026-12-03 15:26:13 UTC  CROP  P15 P15_c02.jpg scan_box=238,733,672,870 size=700x221
2026-12-03 15:26:13 UTC  CROP  P16 P16_c01.jpg scan_box=748,879,962,959 size=700x262
2026-12-03 15:26:13 UTC  CROP  P17 P17_c01.jpg scan_box=1225,1035,1530,1096 size=700x140
2026-12-03 15:27:51 UTC  READINGS  places=13 letters=26 seen_sha256=555ac65792c075a1af53ab775117615e35a25911934a787ae41c6be757292376
2026-12-03 15:31:04 UTC  APPLY  places=13 changed=4 page_sha256=fbbfdfba83943ddeb84367843b905aa65c928122c8739cdcadcfd41a2e988d58 answers_sha256=193bb9e9cbef6a95e914347bc3943060484bc16af5e1a4bdc284984044824a16 unknown_commands=0
2026-12-03 15:31:05 UTC  DONE  all conditions hold
```
