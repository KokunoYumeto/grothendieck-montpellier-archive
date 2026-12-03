# How the run worked: Q57_08_57_064

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_08_57_064

Page: cote 57, scan 64. Written by tools/done.py from out/progress.log, 2026-12-03 09:31:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 34 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 37 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

34 places listed.

| by choice | places |
|---|---|
| a letter | 18 |
| mine | 6 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 13 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 21 |
| low | 7 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 20 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 09:07:52 UTC  PLACES  places=34 pictures=6 his=0 placed_by_map=42
2026-12-03 09:09:36 UTC  CROP  P01 P01_c01.jpg scan_box=279,51,433,153 size=700x464
2026-12-03 09:09:36 UTC  CROP  P03 P03_c01.jpg scan_box=1387,105,1516,168 size=700x342
2026-12-03 09:09:37 UTC  CROP  P04 P04_c01.jpg scan_box=1517,79,1663,165 size=700x412
2026-12-03 09:09:37 UTC  CROP  P06 P06_c01.jpg scan_box=603,151,1198,226 size=700x88
2026-12-03 09:09:37 UTC  CROP  P09 P09_c01.jpg scan_box=1077,236,1249,302 size=700x269
2026-12-03 09:09:37 UTC  CROP  P10 P10_c01.jpg scan_box=1275,238,1501,306 size=700x211
2026-12-03 09:09:37 UTC  CROP  P12 P12_c01.jpg scan_box=452,403,532,468 size=700x569
2026-12-03 09:09:37 UTC  CROP  P13 P13_c01.jpg scan_box=1413,392,1617,473 size=700x278
2026-12-03 09:09:37 UTC  CROP  P13 P13_c02.jpg scan_box=279,478,579,542 size=700x149
2026-12-03 09:09:38 UTC  CROP  P14 P14_c01.jpg scan_box=587,465,948,546 size=700x157
2026-12-03 09:09:38 UTC  CROP  P15 P15_c01.jpg scan_box=1169,468,1330,545 size=700x335
2026-12-03 09:09:38 UTC  CROP  P16 P16_c01.jpg scan_box=275,502,1047,620 size=700x107
2026-12-03 09:09:38 UTC  CROP  P18 P18_c01.jpg scan_box=1246,542,1534,620 size=700x190
2026-12-03 09:09:38 UTC  CROP  P20 P20_c01.jpg scan_box=313,708,454,775 size=700x333
2026-12-03 09:09:38 UTC  CROP  P22 P22_c01.jpg scan_box=710,716,821,814 size=700x618
2026-12-03 09:09:38 UTC  CROP  P23 P23_c01.jpg scan_box=1275,728,1560,802 size=700x182
2026-12-03 09:09:39 UTC  CROP  P23 P23_c02.jpg scan_box=809,773,1302,835 size=700x88
2026-12-03 09:09:39 UTC  CROP  P24 P24_c01.jpg scan_box=299,814,564,893 size=700x209
2026-12-03 09:09:39 UTC  CROP  P26 P26_c01.jpg scan_box=937,939,1079,1010 size=700x350
2026-12-03 09:09:39 UTC  CROP  P27 P27_c01.jpg scan_box=520,1012,878,1074 size=700x121
2026-12-03 09:09:39 UTC  CROP  P28 P28_c01.jpg scan_box=1029,1007,1111,1076 size=700x589
2026-12-03 09:09:40 UTC  CROP  P29 P29_c01.jpg scan_box=1023,1078,1280,1146 size=700x185
2026-12-03 09:09:40 UTC  CROP  P30 P30_c01.jpg scan_box=1475,1070,1666,1149 size=700x290
2026-12-03 09:09:40 UTC  CROP  P31 P31_c01.jpg scan_box=1268,1156,1554,1220 size=700x157
2026-12-03 09:09:40 UTC  CROP  P32 P32_c01.jpg scan_box=1550,1153,1633,1214 size=700x514
2026-12-03 09:09:40 UTC  CROP  P33 P33_c01.jpg scan_box=1166,1221,1249,1289 size=700x573
2026-12-03 09:09:40 UTC  CROP  P35 P35_c01.jpg scan_box=470,1359,665,1422 size=700x226
2026-12-03 09:09:40 UTC  CROP  P36 P36_c01.jpg scan_box=352,1523,508,1601 size=700x350
2026-12-03 09:09:41 UTC  CROP  P37 P37_c01.jpg scan_box=913,1511,981,1569 size=700x597
2026-12-03 09:09:41 UTC  CROP  P38 P38_c01.jpg scan_box=358,1670,464,1730 size=700x396
2026-12-03 09:09:41 UTC  CROP  P39 P39_c01.jpg scan_box=1086,1652,1555,1736 size=700x125
2026-12-03 09:09:41 UTC  CROP  P40 P40_c01.jpg scan_box=488,1821,547,1886 size=635x700
2026-12-03 09:09:41 UTC  CROP  P41 P41_c01.jpg scan_box=560,1811,782,1878 size=700x211
2026-12-03 09:09:41 UTC  CROP  P42 P42_c01.jpg scan_box=1358,1800,1652,1885 size=700x202
2026-12-03 09:09:41 UTC  CROP  P43 P43_c01.jpg scan_box=39,494,305,631 size=700x361 on=G02
2026-12-03 09:11:09 UTC  CROP  P16 P16_c02.jpg scan_box=863,494,1124,573 size=700x212
2026-12-03 09:11:09 UTC  CROP  P43 P43_c02.jpg scan_box=108,271,243,457 size=508x700 on=G02
2026-12-03 09:11:51 UTC  READINGS  places=34 letters=68 seen_sha256=7df2d51148ad01c137f3882edebcd52cdb445d1435ce689f5674bf8ed523d420
2026-12-03 09:14:12 UTC  CROP  X01 X01_c01.jpg scan_box=599,140,663,187 size=700x514 on=G01
2026-12-03 09:19:19 UTC  APPLY  places=34 changed=14 page_sha256=41395bf53814f77cce10df2f91df6d798e22db84be6f579688282f76c0b8d476 answers_sha256=9f190ce080d36953d3a29cbd07d96c66a217761852122ad48e807e47cd86d796 unknown_commands=0
2026-12-03 09:19:19 UTC  DONE  all conditions hold
2026-12-03 09:31:23 UTC  DONE  all conditions hold
```
