# How the run worked: FIXA102_78_128

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA102_78_128

Page: cote 78, scan 128. Written by tools/done.py from out/progress.log, 2026-12-01 11:28:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 36 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 8 |

Flags (out/flags.tsv): 3.

## The log

```
2026-12-01 11:12:18 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=0
2026-12-01 11:12:49 UTC  CROP  P01 P01_c01.jpg scan_box=317,34,432,126 size=700x560
2026-12-01 11:12:49 UTC  CROP  P01 P01_c02.jpg scan_box=329,144,389,220 size=553x700
2026-12-01 11:12:49 UTC  CROP  P01 P01_c03.jpg scan_box=330,252,517,350 size=700x367 on=G02
2026-12-01 11:12:49 UTC  CROP  P02 P02_c01.jpg scan_box=899,171,1215,359 size=700x416 on=page.jpg
2026-12-01 11:12:49 UTC  CROP  P02 P02_c02.jpg scan_box=547,335,1099,443 size=700x137 on=page.jpg
2026-12-01 11:12:50 UTC  CROP  P02 P02_c03.jpg scan_box=1103,327,1631,431 size=700x138 on=page.jpg
2026-12-01 11:13:01 UTC  CROP  P02 P02_c04.jpg scan_box=799,411,1095,611 size=700x473 on=page.jpg
2026-12-01 11:13:01 UTC  CROP  P02 P02_c05.jpg scan_box=1291,415,1591,527 size=700x261 on=page.jpg
2026-12-01 11:13:01 UTC  CROP  P03 P03_c01.jpg scan_box=173,564,359,689 size=700x470
2026-12-01 11:13:01 UTC  CROP  P03 P03_c02.jpg scan_box=388,562,559,691 size=700x528
2026-12-01 11:13:02 UTC  CROP  P03 P03_c03.jpg scan_box=561,557,819,692 size=700x366
2026-12-01 11:13:02 UTC  CROP  P04 P04_c01.jpg scan_box=171,682,304,806 size=700x653 on=page.jpg
2026-12-01 11:13:21 UTC  CROP  P04 P04_c02.jpg scan_box=783,696,1108,803 size=700x230
2026-12-01 11:13:21 UTC  CROP  P05 P05_c01.jpg scan_box=237,854,546,963 size=700x247
2026-12-01 11:13:21 UTC  CROP  P05 P05_c02.jpg scan_box=1015,826,1363,924 size=700x197
2026-12-01 11:13:21 UTC  CROP  P07 P07_c01.jpg scan_box=238,978,681,1064 size=700x136
2026-12-01 11:13:21 UTC  CROP  P07 P07_c02.jpg scan_box=697,940,918,1043 size=700x326
2026-12-01 11:13:22 UTC  CROP  P08 P08_c01.jpg scan_box=264,1204,326,1301 size=447x700
2026-12-01 11:13:49 UTC  CROP  P08 P08_c02.jpg scan_box=374,1275,604,1417 size=700x432
2026-12-01 11:13:49 UTC  CROP  P08 P08_c03.jpg scan_box=236,1443,461,1528 size=700x264
2026-12-01 11:13:49 UTC  CROP  P08 P08_c04.jpg scan_box=209,1591,584,1719 size=700x239 on=G06
2026-12-01 11:13:49 UTC  CROP  P09 P09_c01.jpg scan_box=259,1723,506,1853 size=700x368
2026-12-01 11:13:49 UTC  CROP  P09 P09_c02.jpg scan_box=552,1716,909,1858 size=700x278
2026-12-01 11:13:49 UTC  CROP  P09 P09_c03.jpg scan_box=923,1689,1278,1888 size=700x392
2026-12-01 11:14:14 UTC  CROP  P10 P10_c01.jpg scan_box=250,1887,360,2088 size=383x700
2026-12-01 11:14:14 UTC  CROP  P10 P10_c02.jpg scan_box=389,1885,704,2014 size=700x287
2026-12-01 11:14:14 UTC  CROP  P10 P10_c03.jpg scan_box=710,1912,1021,1996 size=700x189
2026-12-01 11:14:14 UTC  CROP  P10 P10_c04.jpg scan_box=1020,1850,1277,2007 size=700x428
2026-12-01 11:14:14 UTC  CROP  P11 P11_c01.jpg scan_box=302,2060,642,2220 size=700x329 on=G07
2026-12-01 11:14:14 UTC  CROP  P12 P12_c01.jpg scan_box=553,2157,799,2242 size=700x242
2026-12-01 11:14:31 UTC  CROP  P12 P12_c02.jpg scan_box=703,2050,1080,2151 size=700x188
2026-12-01 11:14:31 UTC  CROP  P12 P12_c03.jpg scan_box=1141,2040,1419,2144 size=700x262
2026-12-01 11:14:31 UTC  CROP  P10 P10_c05.jpg scan_box=655,1927,903,2060 size=700x375 on=page.jpg
2026-12-01 11:14:31 UTC  CROP  P10 P10_c06.jpg scan_box=439,1903,608,2068 size=700x683 on=page.jpg
2026-12-01 11:14:31 UTC  CROP  P02 P02_c06.jpg scan_box=1351,435,1583,507 size=700x217 on=page.jpg
2026-12-01 11:14:31 UTC  CROP  P08 P08_c05.jpg scan_box=455,1249,604,1417 size=621x700 on=page.jpg
2026-12-01 11:15:23 UTC  READINGS  places=12 letters=24 seen_sha256=076ad84c4ba9a0d3fe6415e1a1be68626532c9e0bf73612aba8a98a427e5e3e3
2026-12-01 11:16:27 UTC  APPLY  places=12 changed=7 page_sha256=15eecc132310f55f5dc6bfffa22012c599f21dc72cca692881782ea4b9c237a1 answers_sha256=213f4a9127c1fb221be09ccc40b80f8124dfb974524b2d69207a46b2910dba6f unknown_commands=0
2026-12-01 11:17:08 UTC  DONE  all conditions hold
2026-12-01 11:28:56 UTC  DONE  all conditions hold
```
