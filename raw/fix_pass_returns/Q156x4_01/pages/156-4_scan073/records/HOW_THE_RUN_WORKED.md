# How the run worked: Q156x4_01_156-4_073

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4_01_156-4_073

Page: cote 156-4, scan 73. Written by tools/done.py from out/progress.log, 2026-12-03 09:07:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 27 place pictures, 7 `_his` pictures |
| step 2, cut with crop.py | 28 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

27 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 13 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 4 |
| SENSE | 7 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 5 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 22 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 08:47:21 UTC  PLACES  places=27 pictures=5 his=7 placed_by_map=34
2026-12-03 08:50:16 UTC  CROP  P01 P01_c01.jpg scan_box=808,21,916,137 size=652x700
2026-12-03 08:50:16 UTC  CROP  P03 P03_c01.jpg scan_box=1295,164,1366,243 size=629x700
2026-12-03 08:50:16 UTC  CROP  P07 P07_c01.jpg scan_box=1336,528,1582,594 size=700x188
2026-12-03 08:50:16 UTC  CROP  P08 P08_c01.jpg scan_box=1582,513,1665,581 size=700x573
2026-12-03 08:50:17 UTC  CROP  P10 P10_c01.jpg scan_box=864,729,1006,806 size=700x380
2026-12-03 08:50:17 UTC  CROP  P11 P11_c01.jpg scan_box=1131,689,1197,805 size=398x700
2026-12-03 08:50:17 UTC  CROP  P12 P12_c01.jpg scan_box=1363,731,1480,803 size=700x431
2026-12-03 08:50:17 UTC  CROP  P13 P13_c01.jpg scan_box=616,838,704,936 size=629x700
2026-12-03 08:50:17 UTC  CROP  P14 P14_c01.jpg scan_box=293,968,489,1042 size=700x264
2026-12-03 08:50:18 UTC  CROP  P15 P15_c01.jpg scan_box=510,966,719,1044 size=700x261
2026-12-03 08:50:18 UTC  CROP  P16 P16_c01.jpg scan_box=1159,930,1478,1031 size=700x222
2026-12-03 08:50:18 UTC  CROP  P19 P19_c01.jpg scan_box=386,1059,803,1152 size=700x156
2026-12-03 08:50:18 UTC  CROP  P20 P20_c01.jpg scan_box=1536,1038,1612,1138 size=532x700
2026-12-03 08:50:18 UTC  CROP  P21 P21_c01.jpg scan_box=573,1155,738,1249 size=700x399
2026-12-03 08:50:19 UTC  CROP  P23 P23_c01.jpg scan_box=435,1250,590,1348 size=700x443
2026-12-03 08:50:19 UTC  CROP  P25 P25_c01.jpg scan_box=292,1470,721,1620 size=700x245
2026-12-03 08:50:19 UTC  CROP  P26 P26_c01.jpg scan_box=657,1611,1018,1737 size=700x244
2026-12-03 08:50:19 UTC  CROP  P27 P27_c01.jpg scan_box=1382,1674,1646,1763 size=700x236
2026-12-03 08:50:19 UTC  CROP  P28 P28_c01.jpg scan_box=707,1793,1044,1884 size=700x189
2026-12-03 08:50:19 UTC  CROP  P29 P29_c01.jpg scan_box=699,1880,1307,1955 size=700x86
2026-12-03 08:50:20 UTC  CROP  P30 P30_c01.jpg scan_box=678,2025,1035,2107 size=700x161
2026-12-03 08:50:20 UTC  CROP  P31 P31_c01.jpg scan_box=968,2041,1638,2143 size=700x107
2026-12-03 08:50:20 UTC  CROP  P32 P32_c01.jpg scan_box=1291,2117,1518,2256 size=700x429
2026-12-03 08:50:20 UTC  CROP  P33 P33_c01.jpg scan_box=683,2158,1101,2232 size=700x124
2026-12-03 08:50:20 UTC  CROP  P34 P34_c01.jpg scan_box=948,2224,1099,2304 size=700x371
2026-12-03 08:50:20 UTC  CROP  P35 P35_c01.jpg scan_box=22,28,309,459 size=466x700 on=G01
2026-12-03 08:53:42 UTC  CROP  P08 P08_c02.jpg scan_box=972,422,1339,514 size=700x175 on=G01
2026-12-03 08:53:42 UTC  CROP  P36 P36_c01.jpg scan_box=812,24,914,80 size=700x384 on=G01
2026-12-03 08:56:15 UTC  READINGS  places=27 letters=51 seen_sha256=384c2e5880a44b181eefe4e032a110f723a213f75b2c28ce600e0f4f75aca302
2026-12-03 08:59:46 UTC  CROP  P31 P31_c02.jpg scan_box=1224,2069,1366,2126 size=700x281 on=G05
2026-12-03 08:59:46 UTC  CROP  P32 P32_c02.jpg scan_box=1358,2114,1437,2195 size=683x700 on=G05
2026-12-03 09:00:07 UTC  CROP  P17 P17_c01.jpg scan_box=1492,923,1598,1001 size=700x515
2026-12-03 09:07:11 UTC  APPLY  places=27 changed=22 page_sha256=c3759f39554918459965b0fe85fe7fed7f44391f4420b124cfa0cb4864746830 answers_sha256=c2b1db27d70afecbb5993ad36877a874004dac81ba47aea6c0ff4b39ddcd1da1 unknown_commands=0
2026-12-03 09:07:11 UTC  DONE  all conditions hold
2026-12-03 09:07:52 UTC  DONE  all conditions hold
```
