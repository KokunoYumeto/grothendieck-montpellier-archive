# How the run worked: Q156x7_03_156-7_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_03_156-7_024

Page: cote 156-7, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 12:20:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |
| kept, without a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:09:31 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=10
2026-12-03 12:11:21 UTC  CROP  P02 P02_c01.jpg scan_box=543,182,729,249 size=700x252
2026-12-03 12:11:21 UTC  CROP  P04 P04_c01.jpg scan_box=441,361,625,438 size=700x293
2026-12-03 12:11:21 UTC  CROP  P04 P04_c02.jpg scan_box=1114,280,1601,427 size=700x211
2026-12-03 12:11:22 UTC  CROP  P04 P04_c03.jpg scan_box=630,491,1019,563 size=700x130
2026-12-03 12:11:22 UTC  CROP  P05 P05_c01.jpg scan_box=393,664,855,730 size=700x100 on=G03
2026-12-03 12:11:22 UTC  CROP  P06 P06_c01.jpg scan_box=241,849,328,920 size=700x571 on=G03
2026-12-03 12:11:22 UTC  CROP  P07 P07_c01.jpg scan_box=542,841,911,902 size=700x116 on=G03
2026-12-03 12:11:22 UTC  CROP  P09 P09_c01.jpg scan_box=676,1116,1005,1191 size=700x160
2026-12-03 12:11:22 UTC  CROP  P09 P09_c02.jpg scan_box=1272,1193,1656,1268 size=700x137
2026-12-03 12:11:23 UTC  CROP  P09 P09_c03.jpg scan_box=825,1303,1022,1386 size=700x295
2026-12-03 12:11:23 UTC  CROP  P10 P10_c01.jpg scan_box=425,1552,862,1649 size=700x155
2026-12-03 12:11:23 UTC  CROP  P10 P10_c02.jpg scan_box=959,1743,1369,1853 size=700x188
2026-12-03 12:11:23 UTC  CROP  P12 P12_c01.jpg scan_box=28,637,356,881 size=700x521
2026-12-03 12:13:10 UTC  READINGS  places=15 letters=29 seen_sha256=d471f54c01c0b63c63dd7a4143ca194986a036ce94069cc074dcad354269e5e7
2026-12-03 12:15:22 UTC  CROP  P04 P04_c04.jpg scan_box=505,598,624,665 size=700x394 on=G03
2026-12-03 12:15:22 UTC  CROP  P13 P13_c01.jpg scan_box=4,1159,90,1453 size=205x700 on=G04
2026-12-03 12:15:22 UTC  CROP  P14 P14_c01.jpg scan_box=96,1276,265,1453 size=668x700 on=G04
2026-12-03 12:15:23 UTC  CROP  P10 P10_c03.jpg scan_box=250,2023,320,2121 size=500x700
2026-12-03 12:18:36 UTC  APPLY  places=15 changed=4 page_sha256=7581a8c5e8768f954c0ff46cd4d44733c45b96eb703523b53b2207a7414c6d5c answers_sha256=8d78ec7ab97d1b3a2e9888e04dce63b7c410bc68d3a060e799db4b2f01a2751e unknown_commands=0
2026-12-03 12:18:36 UTC  DONE  all conditions hold
2026-12-03 12:20:24 UTC  APPLY  places=15 changed=4 page_sha256=7581a8c5e8768f954c0ff46cd4d44733c45b96eb703523b53b2207a7414c6d5c answers_sha256=8d78ec7ab97d1b3a2e9888e04dce63b7c410bc68d3a060e799db4b2f01a2751e unknown_commands=0
2026-12-03 12:20:24 UTC  DONE  all conditions hold
2026-12-03 12:20:25 UTC  DONE  all conditions hold
```
