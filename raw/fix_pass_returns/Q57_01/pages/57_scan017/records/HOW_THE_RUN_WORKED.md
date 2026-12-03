# How the run worked: Q57_01_57_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_01_57_017

Page: cote 57, scan 17. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 6 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:31:05 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=12
2026-12-03 15:32:07 UTC  CROP  P14 P14_c01.jpg scan_box=1267,927,1727,1266 size=700x516 on=G02
2026-12-03 15:32:07 UTC  CROP  P01 P01_c01.jpg scan_box=177,281,344,395 size=700x478
2026-12-03 15:32:07 UTC  CROP  P02 P02_c01.jpg scan_box=430,433,660,578 size=700x441
2026-12-03 15:32:08 UTC  CROP  P04 P04_c01.jpg scan_box=197,1027,638,1161 size=700x213
2026-12-03 15:32:08 UTC  CROP  P05 P05_c01.jpg scan_box=514,1160,738,1248 size=700x275
2026-12-03 15:32:08 UTC  CROP  P06 P06_c01.jpg scan_box=197,1264,417,1345 size=700x258
2026-12-03 15:32:08 UTC  CROP  P07 P07_c01.jpg scan_box=550,1478,642,1581 size=625x700 on=G03
2026-12-03 15:32:08 UTC  CROP  P07 P07_c02.jpg scan_box=959,1429,1137,1531 size=700x401 on=G03
2026-12-03 15:32:09 UTC  CROP  P08 P08_c01.jpg scan_box=134,1580,352,1665 size=700x273 on=G03
2026-12-03 15:32:09 UTC  CROP  P09 P09_c01.jpg scan_box=881,1592,1055,1729 size=700x551
2026-12-03 15:32:09 UTC  CROP  P10 P10_c01.jpg scan_box=543,1747,659,1872 size=650x700 on=G04
2026-12-03 15:32:09 UTC  CROP  P10 P10_c02.jpg scan_box=1169,1709,1457,1851 size=700x345 on=G04
2026-12-03 15:32:10 UTC  CROP  P11 P11_c01.jpg scan_box=638,1881,1002,2002 size=700x233 on=G04
2026-12-03 15:32:10 UTC  CROP  P11 P11_c02.jpg scan_box=1033,1881,1197,1996 size=700x491 on=G04
2026-12-03 15:32:10 UTC  CROP  P12 P12_c01.jpg scan_box=637,2024,823,2103 size=700x297
2026-12-03 15:32:10 UTC  CROP  P12 P12_c02.jpg scan_box=818,2025,1211,2207 size=700x324
2026-12-03 15:33:43 UTC  READINGS  places=12 letters=23 seen_sha256=3583d0c5c0952fab1e616d955f2960580f4c23645d6a389544e8759d33715673
2026-12-03 15:36:22 UTC  APPLY  places=12 changed=5 page_sha256=1a16f92559524c985ec885b6fc9e4acf0ef0145a4ff9b45bb374c230e04a8b73 answers_sha256=46e6a08a68bfd5d562421a1112bd67d6895d7c47c71ed9cc72c65c855acaca7a unknown_commands=0
2026-12-03 15:36:22 UTC  DONE  all conditions hold
2026-12-03 16:02:26 UTC  DONE  all conditions hold
```
