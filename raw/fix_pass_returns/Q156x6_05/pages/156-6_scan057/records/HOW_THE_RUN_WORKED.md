# How the run worked: Q156x6_05_156-6_057

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x6_05_156-6_057

Page: cote 156-6, scan 57. Written by tools/done.py from out/progress.log, 2026-12-03 13:13:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 13:10:07 UTC  PLACES  places=15 pictures=5 his=4 placed_by_map=16
2026-12-03 13:11:04 UTC  CROP  P02 P02_c01.jpg scan_box=954,203,1149,308 size=700x377
2026-12-03 13:11:04 UTC  CROP  P03 P03_c01.jpg scan_box=1148,460,1243,518 size=700x427
2026-12-03 13:11:04 UTC  CROP  P04 P04_c01.jpg scan_box=825,564,1031,626 size=700x211
2026-12-03 13:11:04 UTC  CROP  P05 P05_c01.jpg scan_box=311,654,390,741 size=636x700
2026-12-03 13:11:04 UTC  CROP  P06 P06_c01.jpg scan_box=415,656,690,732 size=700x193
2026-12-03 13:11:04 UTC  CROP  P07 P07_c01.jpg scan_box=1046,928,1199,1014 size=700x393
2026-12-03 13:11:05 UTC  CROP  P08 P08_c01.jpg scan_box=1124,1139,1324,1237 size=700x343
2026-12-03 13:11:05 UTC  CROP  P09 P09_c01.jpg scan_box=1307,1134,1411,1263 size=564x700
2026-12-03 13:11:05 UTC  CROP  P10 P10_c01.jpg scan_box=1461,1132,1663,1250 size=700x409
2026-12-03 13:11:05 UTC  CROP  P11 P11_c01.jpg scan_box=497,1280,884,1371 size=700x165
2026-12-03 13:11:05 UTC  CROP  P11 P11_c02.jpg scan_box=922,1259,1036,1361 size=700x626
2026-12-03 13:11:05 UTC  CROP  P13 P13_c01.jpg scan_box=541,1468,1076,1590 size=700x160
2026-12-03 13:11:06 UTC  CROP  P14 P14_c01.jpg scan_box=333,1615,468,1723 size=700x560
2026-12-03 13:11:06 UTC  CROP  P15 P15_c01.jpg scan_box=456,1792,757,1951 size=700x370
2026-12-03 13:11:06 UTC  CROP  P16 P16_c01.jpg scan_box=1254,1846,1616,1981 size=700x261
2026-12-03 13:11:06 UTC  CROP  P16 P16_c02.jpg scan_box=320,1961,746,2052 size=700x150
2026-12-03 13:12:18 UTC  READINGS  places=15 letters=30 seen_sha256=4f1faf85980b41df46ac0853460d14d942375620a2d2cb1e72186e2d8e3ce4f6
2026-12-03 13:12:59 UTC  CROP  P14 P14_c02.jpg scan_box=478,1598,917,1707 size=700x174
2026-12-03 13:12:59 UTC  CROP  P16 P16_c03.jpg scan_box=456,2143,682,2221 size=700x242
2026-12-03 13:13:55 UTC  APPLY  places=15 changed=7 page_sha256=14ad1b8fa2a4e6045108fc04efd13b403f9471cdb5e556b90cbeebf2c49f6c19 answers_sha256=6694d2d2afa8ca387289977484d1015f4e3ab7469b42c014d05b3bc5442e9c5e unknown_commands=0
2026-12-03 13:13:55 UTC  DONE  all conditions hold
```
