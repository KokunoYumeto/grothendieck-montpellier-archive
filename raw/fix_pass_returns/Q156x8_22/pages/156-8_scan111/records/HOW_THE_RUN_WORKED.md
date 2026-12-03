# How the run worked: Q156x8_22_156-8_111

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x8_22_156-8_111

Page: cote 156-8, scan 111. Written by tools/done.py from out/progress.log, 2026-12-03 12:51:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 14 |
| mine | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 9 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 19 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 9 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:46:12 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=22
2026-12-03 12:47:36 UTC  CROP  P01 P01_c01.jpg scan_box=837,52,991,166 size=700x518
2026-12-03 12:47:36 UTC  CROP  P05 P05_c01.jpg scan_box=1139,284,1313,398 size=700x459
2026-12-03 12:47:36 UTC  CROP  P06 P06_c01.jpg scan_box=1306,470,1647,627 size=700x322
2026-12-03 12:47:36 UTC  CROP  P08 P08_c01.jpg scan_box=1234,597,1363,690 size=700x505
2026-12-03 12:47:36 UTC  CROP  P11 P11_c01.jpg scan_box=692,805,794,902 size=700x666
2026-12-03 12:47:36 UTC  CROP  P11 P11_c02.jpg scan_box=1116,910,1224,1014 size=700x674
2026-12-03 12:47:37 UTC  CROP  P12 P12_c01.jpg scan_box=1221,906,1575,1007 size=700x200
2026-12-03 12:47:37 UTC  CROP  P15 P15_c01.jpg scan_box=364,1752,453,1866 size=546x700
2026-12-03 12:47:37 UTC  CROP  P16 P16_c01.jpg scan_box=730,1735,969,1847 size=700x328
2026-12-03 12:47:37 UTC  CROP  P17 P17_c01.jpg scan_box=1137,1758,1270,1817 size=700x311
2026-12-03 12:47:37 UTC  CROP  P18 P18_c01.jpg scan_box=1140,1822,1268,1916 size=700x514
2026-12-03 12:47:37 UTC  CROP  P20 P20_c01.jpg scan_box=393,2114,501,2200 size=700x557
2026-12-03 12:47:38 UTC  CROP  P23 P23_c01.jpg scan_box=14,62,463,312 size=700x390
2026-12-03 12:47:38 UTC  CROP  P23 P23_c02.jpg scan_box=15,275,359,630 size=678x700
2026-12-03 12:48:45 UTC  READINGS  places=20 letters=39 seen_sha256=64a968d694cc63057129a75b384c5a0cab17e6598cad2922b32f490200ed9acb
2026-12-03 12:50:06 UTC  CROP  P14 P14_c01.jpg scan_box=1255,1551,1413,1663 size=700x496
2026-12-03 12:50:06 UTC  CROP  P10 P10_c01.jpg scan_box=415,742,814,815 size=700x128
2026-12-03 12:50:06 UTC  CROP  P13 P13_c01.jpg scan_box=296,1587,566,1695 size=700x280
2026-12-03 12:50:06 UTC  CROP  X01 X01_c01.jpg scan_box=652,1013,756,1106 size=700x626 on=G02
2026-12-03 12:51:42 UTC  APPLY  places=20 changed=7 page_sha256=2a1e57a2013b10af27c82def0995e11d44a833e622c98d768b79919eea14b0c5 answers_sha256=3efc78dfcd7cc73395cb3ddb35fffd28d44bbd847f04a1a230c83e1cded01864 unknown_commands=0
2026-12-03 12:51:42 UTC  DONE  all conditions hold
```
