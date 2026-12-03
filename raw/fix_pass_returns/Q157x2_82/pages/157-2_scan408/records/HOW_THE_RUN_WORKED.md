# How the run worked: Q157x2_82_157-2_408

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_82_157-2_408

Page: cote 157-2, scan 408. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:44 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=15
2026-12-03 15:55:10 UTC  CROP  P03 P03_c01.jpg scan_box=250,489,371,582 size=700x538
2026-12-03 15:55:10 UTC  CROP  P05 P05_c01.jpg scan_box=590,648,672,734 size=667x700
2026-12-03 15:55:10 UTC  CROP  P07 P07_c01.jpg scan_box=652,732,920,831 size=700x259
2026-12-03 15:55:10 UTC  CROP  P08 P08_c01.jpg scan_box=852,821,987,888 size=700x347
2026-12-03 15:55:10 UTC  CROP  P09 P09_c01.jpg scan_box=594,950,734,1080 size=700x650
2026-12-03 15:55:11 UTC  CROP  P10 P10_c01.jpg scan_box=1190,1166,1427,1293 size=700x375
2026-12-03 15:55:11 UTC  CROP  P11 P11_c01.jpg scan_box=1552,1242,1665,1352 size=700x681
2026-12-03 15:55:11 UTC  CROP  P14 P14_c01.jpg scan_box=625,1544,1066,1651 size=700x170
2026-12-03 15:55:11 UTC  CROP  P15 P15_c01.jpg scan_box=629,1879,1035,2178 size=700x516
2026-12-03 15:55:11 UTC  CROP  P15 P15_c02.jpg scan_box=1033,1870,1402,2176 size=700x580
2026-12-03 15:55:11 UTC  CROP  P01 P01_c01.jpg scan_box=1305,150,1464,226 size=700x335
2026-12-03 15:55:12 UTC  CROP  P04 P04_c01.jpg scan_box=260,577,513,634 size=700x158
2026-12-03 15:56:08 UTC  READINGS  places=9 letters=9 seen_sha256=12cddae5aa52c1eae83d38561d2f1b9bacede16a62a85bf67f0f307bd3d2bc81
2026-12-03 15:58:16 UTC  APPLY  places=9 changed=7 page_sha256=153546cfb23a968c692ea3acd2551cbe2677026e75bf36f4c6aba5fb8ec08cff answers_sha256=ff3e554f4f0ac3810522f5ad327e6e045e27ad8c8e1443ebc12122b5ed14c02a unknown_commands=0
2026-12-03 15:58:16 UTC  DONE  all conditions hold
```
