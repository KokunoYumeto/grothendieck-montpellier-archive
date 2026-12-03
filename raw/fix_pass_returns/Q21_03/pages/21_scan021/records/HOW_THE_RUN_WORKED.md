# How the run worked: Q21_03_21_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q21_03_21_021

Page: cote 21, scan 21. Written by tools/done.py from out/progress.log, 2026-12-03 08:51:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 12 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:42:14 UTC  PLACES  places=22 pictures=5 his=0 placed_by_map=30
2026-12-03 08:43:43 UTC  CROP  P03 P03_c01.jpg scan_box=638,107,733,166 size=700x435
2026-12-03 08:43:43 UTC  CROP  P05 P05_c01.jpg scan_box=886,22,1303,123 size=700x170
2026-12-03 08:43:43 UTC  CROP  P05 P05_c02.jpg scan_box=1267,21,1677,172 size=700x258
2026-12-03 08:43:44 UTC  CROP  P07 P07_c01.jpg scan_box=632,167,740,247 size=700x519
2026-12-03 08:43:44 UTC  CROP  P08 P08_c01.jpg scan_box=1074,191,1264,267 size=700x280
2026-12-03 08:43:44 UTC  CROP  P09 P09_c01.jpg scan_box=402,281,477,374 size=565x700
2026-12-03 08:43:44 UTC  CROP  P10 P10_c01.jpg scan_box=501,281,587,390 size=552x700
2026-12-03 08:43:44 UTC  CROP  P12 P12_c01.jpg scan_box=272,394,515,490 size=700x277
2026-12-03 08:43:44 UTC  CROP  P13 P13_c01.jpg scan_box=845,382,1173,475 size=700x198
2026-12-03 08:43:44 UTC  CROP  P15 P15_c01.jpg scan_box=826,536,932,616 size=700x528
2026-12-03 08:43:45 UTC  CROP  P16 P16_c01.jpg scan_box=1330,524,1564,604 size=700x239
2026-12-03 08:43:45 UTC  CROP  P17 P17_c01.jpg scan_box=187,608,327,673 size=700x325
2026-12-03 08:43:45 UTC  CROP  P18 P18_c01.jpg scan_box=652,652,778,717 size=700x361
2026-12-03 08:43:45 UTC  CROP  P20 P20_c01.jpg scan_box=325,1163,426,1230 size=700x464
2026-12-03 08:43:45 UTC  CROP  P21 P21_c01.jpg scan_box=710,1169,973,1234 size=700x173
2026-12-03 08:43:45 UTC  CROP  P22 P22_c01.jpg scan_box=333,1276,467,1341 size=700x340
2026-12-03 08:43:46 UTC  CROP  P26 P26_c01.jpg scan_box=895,1319,1250,1394 size=700x148
2026-12-03 08:43:46 UTC  CROP  P27 P27_c01.jpg scan_box=670,1755,824,1876 size=700x550
2026-12-03 08:43:46 UTC  CROP  P27 P27_c02.jpg scan_box=955,1777,1149,1835 size=700x209
2026-12-03 08:43:46 UTC  CROP  P28 P28_c01.jpg scan_box=511,1888,735,1949 size=700x191 on=G05
2026-12-03 08:43:46 UTC  CROP  P29 P29_c01.jpg scan_box=1193,1999,1298,2081 size=700x547
2026-12-03 08:43:46 UTC  CROP  P29 P29_c02.jpg scan_box=884,2013,981,2078 size=700x469
2026-12-03 08:43:47 UTC  CROP  P31 P31_c01.jpg scan_box=19,720,399,1127 size=654x700 on=page.jpg
2026-12-03 08:45:35 UTC  READINGS  places=22 letters=43 seen_sha256=3e9e668310e8b2ca1ebfb7225bf595bff74f42871b1f3d8abec93cc5758191ff
2026-12-03 08:47:02 UTC  CROP  P12 P12_c02.jpg scan_box=429,401,519,490 size=700x692
2026-12-03 08:47:03 UTC  CROP  P31 P31_c02.jpg scan_box=26,785,261,935 size=700x447 on=page.jpg
2026-12-03 08:49:03 UTC  APPLY  places=22 changed=8 page_sha256=31e88a9edfc0a4afd7a8bb673bf948dab98e799f7809822cb13e96e1b0a90533 answers_sha256=0b5242ad2386cd662d83fa1214066dcd30c799b50891041de5006ca03515262a unknown_commands=0
2026-12-03 08:49:04 UTC  DONE  all conditions hold
2026-12-03 08:51:36 UTC  APPLY  places=22 changed=8 page_sha256=31e88a9edfc0a4afd7a8bb673bf948dab98e799f7809822cb13e96e1b0a90533 answers_sha256=f4c165c629913eb29ef97db46199a2f8f99c68092c3022e510015b5bf7e5e494 unknown_commands=0
2026-12-03 08:51:36 UTC  DONE  all conditions hold
```
