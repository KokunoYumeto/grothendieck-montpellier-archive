# How the run worked: Q137_03_137_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q137_03_137_011

Page: cote 137, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 12:23:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:14:39 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=24
2026-12-03 12:16:34 UTC  CROP  P04 P04_c01.jpg scan_box=596,492,930,580 size=700x184
2026-12-03 12:16:34 UTC  CROP  P11 P11_c01.jpg scan_box=682,1150,1117,1237 size=700x140
2026-12-03 12:16:34 UTC  CROP  P12 P12_c01.jpg scan_box=1134,1140,1433,1229 size=700x208
2026-12-03 12:16:34 UTC  CROP  P13 P13_c01.jpg scan_box=190,1248,393,1342 size=700x324 on=page.jpg
2026-12-03 12:16:34 UTC  CROP  P14 P14_c01.jpg scan_box=850,1229,1108,1317 size=700x239
2026-12-03 12:16:34 UTC  CROP  P15 P15_c01.jpg scan_box=1218,1205,1432,1296 size=700x298
2026-12-03 12:16:35 UTC  CROP  P16 P16_c01.jpg scan_box=434,1398,582,1522 size=700x586
2026-12-03 12:16:35 UTC  CROP  P17 P17_c01.jpg scan_box=545,1378,1001,1466 size=700x135
2026-12-03 12:16:35 UTC  CROP  P17 P17_c02.jpg scan_box=996,1359,1489,1450 size=700x129
2026-12-03 12:16:35 UTC  CROP  P17 P17_c03.jpg scan_box=479,1444,1277,1534 size=700x79
2026-12-03 12:16:35 UTC  CROP  P19 P19_c01.jpg scan_box=338,1781,619,1851 size=700x174
2026-12-03 12:16:35 UTC  CROP  P20 P20_c01.jpg scan_box=849,1736,1015,1828 size=700x388
2026-12-03 12:16:35 UTC  CROP  P21 P21_c01.jpg scan_box=698,1824,831,1902 size=700x411
2026-12-03 12:16:36 UTC  CROP  P22 P22_c01.jpg scan_box=627,1911,796,1993 size=700x340
2026-12-03 12:16:36 UTC  CROP  P23 P23_c01.jpg scan_box=909,1897,1010,1958 size=700x423
2026-12-03 12:16:36 UTC  CROP  P24 P24_c01.jpg scan_box=353,2014,495,2097 size=700x409
2026-12-03 12:17:53 UTC  CROP  P17 P17_c04.jpg scan_box=605,1457,1090,1543 size=700x124
2026-12-03 12:18:16 UTC  READINGS  places=15 letters=29 seen_sha256=cb859805fa2bcd8c4d5edd78706b752cb2616cc50a95911b24a59f65a08cd96c
2026-12-03 12:20:33 UTC  CROP  X01 X01_c01.jpg scan_box=1030,1953,1276,2042 size=700x253 on=G04
2026-12-03 12:22:35 UTC  APPLY  places=15 changed=11 page_sha256=83429d28fb189fde9b7e09f9643065ac78b80507e0f464d8a4881cd8609bb479 answers_sha256=35bcc01b20011c9b0c17f70d43b3542e9547ec721f753e20ffd3129e9ab72bb0 unknown_commands=0
2026-12-03 12:22:35 UTC  DONE  all conditions hold
2026-12-03 12:23:17 UTC  DONE  all conditions hold
```
