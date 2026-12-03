# How the run worked: Q156x7_18_156-7_098

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x7_18_156-7_098

Page: cote 156-7, scan 98. Written by tools/done.py from out/progress.log, 2026-12-03 14:34:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 14 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:28:29 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=35
2026-12-03 14:30:23 UTC  CROP  P01 P01_c01.jpg scan_box=657,63,854,129 size=700x235
2026-12-03 14:30:23 UTC  CROP  P02 P02_c01.jpg scan_box=774,132,905,198 size=700x353
2026-12-03 14:30:23 UTC  CROP  P04 P04_c01.jpg scan_box=290,309,397,378 size=700x451
2026-12-03 14:30:23 UTC  CROP  P05 P05_c01.jpg scan_box=1196,270,1399,347 size=700x266
2026-12-03 14:30:23 UTC  CROP  P06 P06_c01.jpg scan_box=689,348,897,428 size=700x269
2026-12-03 14:30:23 UTC  CROP  P08 P08_c01.jpg scan_box=670,573,809,646 size=700x368
2026-12-03 14:30:24 UTC  CROP  P09 P09_c01.jpg scan_box=1156,532,1401,622 size=700x257
2026-12-03 14:30:24 UTC  CROP  P16 P16_c01.jpg scan_box=1097,1036,1158,1135 size=431x700
2026-12-03 14:30:24 UTC  CROP  P17 P17_c01.jpg scan_box=1101,1174,1603,1257 size=700x116
2026-12-03 14:30:24 UTC  CROP  P18 P18_c01.jpg scan_box=496,1276,701,1390 size=700x389
2026-12-03 14:30:24 UTC  CROP  P20 P20_c01.jpg scan_box=911,1270,1013,1336 size=700x453
2026-12-03 14:30:24 UTC  CROP  P21 P21_c01.jpg scan_box=1364,1237,1469,1326 size=700x593
2026-12-03 14:30:24 UTC  CROP  P25 P25_c01.jpg scan_box=709,1627,942,1709 size=700x246
2026-12-03 14:30:25 UTC  CROP  P26 P26_c01.jpg scan_box=507,1712,1095,1817 size=700x125
2026-12-03 14:30:25 UTC  CROP  P29 P29_c01.jpg scan_box=568,1990,1026,2100 size=700x168
2026-12-03 14:30:25 UTC  CROP  P29 P29_c02.jpg scan_box=1172,1936,1542,2064 size=700x242
2026-12-03 14:30:25 UTC  CROP  P30 P30_c01.jpg scan_box=853,2070,1242,2166 size=700x173
2026-12-03 14:30:25 UTC  CROP  P32 P32_c01.jpg scan_box=1332,2137,1529,2233 size=700x341
2026-12-03 14:30:25 UTC  CROP  P35 P35_c01.jpg scan_box=982,2259,1266,2341 size=700x202
2026-12-03 14:31:33 UTC  READINGS  places=18 letters=33 seen_sha256=55b23e2e8a2abbaa1d60e9d8907e3a98adf64b93cca407f62570e6949dedf6a8
2026-12-03 14:31:55 UTC  CROP  X01 X01_c01.jpg scan_box=820,957,899,1024 size=700x594 on=G03
2026-12-03 14:31:55 UTC  CROP  X02 X02_c01.jpg scan_box=1210,2156,1323,2229 size=700x452 on=G06
2026-12-03 14:34:16 UTC  APPLY  places=18 changed=13 page_sha256=a4b32265a97add6a6e8c5056662c21ff79995c1041a0a00ec956f35cb0e69307 answers_sha256=18e5f363537987b2cf5c6b6b2bc8bffa3982ad2970e6eed5b7fc481e286a1cb6 unknown_commands=0
2026-12-03 14:34:16 UTC  DONE  all conditions hold
```
