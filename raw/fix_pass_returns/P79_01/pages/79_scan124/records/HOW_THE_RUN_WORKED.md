# How the run worked: P79_01_79_124

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_01_79_124

Page: cote 79, scan 124. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 30 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 17 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 4 |
| SKELETON | 7 |
| STROKE | 15 |

| confidence | places |
|---|---|
| high | 17 |
| low | 3 |
| medium | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 14 |
| kept, on a close-up | 15 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-01 18:39:54 UTC  PLACES  places=31 pictures=5 his=0 placed_by_map=34
2026-12-01 18:41:25 UTC  CROP  P03 P03_c01.jpg scan_box=803,144,1056,236 size=700x255
2026-12-01 18:41:25 UTC  CROP  P04 P04_c01.jpg scan_box=1166,158,1276,235 size=700x490
2026-12-01 18:41:26 UTC  CROP  P05 P05_c01.jpg scan_box=1333,164,1471,247 size=700x421
2026-12-01 18:41:26 UTC  CROP  P06 P06_c01.jpg scan_box=182,236,502,342 size=700x232
2026-12-01 18:41:27 UTC  CROP  P07 P07_c01.jpg scan_box=18,333,475,461 size=700x196
2026-12-01 18:41:27 UTC  CROP  P08 P08_c01.jpg scan_box=1049,359,1642,483 size=700x146
2026-12-01 18:41:27 UTC  CROP  P09 P09_c01.jpg scan_box=1310,410,1596,532 size=700x299
2026-12-01 18:41:28 UTC  CROP  P11 P11_c01.jpg scan_box=562,549,782,657 size=700x344
2026-12-01 18:41:28 UTC  CROP  P12 P12_c01.jpg scan_box=1080,557,1232,635 size=700x359
2026-12-01 18:41:29 UTC  CROP  P14 P14_c01.jpg scan_box=1412,557,1632,656 size=700x315
2026-12-01 18:41:30 UTC  CROP  P15 P15_c01.jpg scan_box=555,726,1160,864 size=700x160
2026-12-01 18:41:31 UTC  CROP  P17 P17_c01.jpg scan_box=870,823,1180,909 size=700x194
2026-12-01 18:41:31 UTC  CROP  P18 P18_c01.jpg scan_box=277,1077,596,1197 size=700x263
2026-12-01 18:41:32 UTC  CROP  P19 P19_c01.jpg scan_box=510,1228,1014,1387 size=700x221 on=G03
2026-12-01 18:41:33 UTC  CROP  P20 P20_c01.jpg scan_box=1081,1364,1211,1488 size=700x668
2026-12-01 18:41:33 UTC  CROP  P21 P21_c01.jpg scan_box=1203,1339,1391,1429 size=700x335 on=G03
2026-12-01 18:41:34 UTC  CROP  P22 P22_c01.jpg scan_box=633,1484,883,1613 size=700x361
2026-12-01 18:41:34 UTC  CROP  P24 P24_c01.jpg scan_box=1021,1559,1126,1624 size=700x433
2026-12-01 18:41:35 UTC  CROP  P25 P25_c01.jpg scan_box=496,1865,965,1981 size=700x173
2026-12-01 18:41:36 UTC  CROP  P25 P25_c02.jpg scan_box=983,1919,1521,2037 size=700x154
2026-12-01 18:41:36 UTC  CROP  P25 P25_c03.jpg scan_box=1046,2013,1643,2116 size=700x121
2026-12-01 18:41:37 UTC  CROP  P26 P26_c01.jpg scan_box=941,2125,1034,2179 size=700x406
2026-12-01 18:41:37 UTC  CROP  P27 P27_c01.jpg scan_box=1111,2104,1298,2174 size=700x262
2026-12-01 18:41:38 UTC  CROP  P30 P30_c01.jpg scan_box=832,2179,969,2234 size=700x281
2026-12-01 18:41:38 UTC  CROP  P32 P32_c01.jpg scan_box=753,2204,1036,2266 size=700x153
2026-12-01 18:41:39 UTC  CROP  P33 P33_c01.jpg scan_box=481,2245,951,2328 size=700x124
2026-12-01 18:41:39 UTC  CROP  P34 P34_c01.jpg scan_box=1311,2235,1481,2310 size=700x309
2026-12-01 18:41:39 UTC  CROP  P35 P35_c01.jpg scan_box=22,124,731,602 size=700x472 on=G01
2026-12-01 18:41:40 UTC  CROP  P36 P36_c01.jpg scan_box=11,883,462,1373 size=644x700 on=page.jpg
2026-12-01 18:41:40 UTC  CROP  P37 P37_c01.jpg scan_box=18,1438,564,1687 size=700x319
2026-12-01 18:43:58 UTC  READINGS  places=31 letters=59 seen_sha256=b593bea28e35849d93e99e2c5ce9c2863f9e9cf1558915fcec8f782baeb24d70
2026-12-02 07:58:16 UTC  CROP  P18 P18_c02.jpg scan_box=515,1066,771,1195 size=700x353
2026-12-02 07:58:16 UTC  CROP  P19 P19_c02.jpg scan_box=134,1360,852,1497 size=700x134 on=G03
2026-12-02 07:58:16 UTC  CROP  P22 P22_c02.jpg scan_box=622,1504,925,1651 size=700x340
2026-12-02 07:58:16 UTC  CROP  P30 P30_c02.jpg scan_box=632,2166,1095,2248 size=700x124
2026-12-02 08:02:03 UTC  APPLY  places=31 changed=14 page_sha256=41f2593315a6b6f8cdfb430720bb5e20b1aaa2834ec30fd3a0357efe9c2a0d09 answers_sha256=37b0bc0e5a95bb6d3a3f216a5b3dafad4ff9408e61c32880bbb6466dfe06335d unknown_commands=0
2026-12-02 08:02:03 UTC  DONE-NOT-YET  1 missing
2026-12-02 08:02:47 UTC  CROP  X01 X01_c01.jpg scan_box=783,2182,1075,2247 size=700x156 on=G04
2026-12-02 08:03:06 UTC  APPLY  places=31 changed=14 page_sha256=41f2593315a6b6f8cdfb430720bb5e20b1aaa2834ec30fd3a0357efe9c2a0d09 answers_sha256=37b0bc0e5a95bb6d3a3f216a5b3dafad4ff9408e61c32880bbb6466dfe06335d unknown_commands=0
2026-12-02 08:03:06 UTC  DONE  all conditions hold
2026-12-02 08:30:52 UTC  APPLY  places=31 changed=14 page_sha256=41f2593315a6b6f8cdfb430720bb5e20b1aaa2834ec30fd3a0357efe9c2a0d09 answers_sha256=bae6f2001d14e545ca13d2c894f62ec9ddea0732753fbc53012639fa2c3f5354 unknown_commands=0
2026-12-02 08:30:53 UTC  DONE  all conditions hold
2026-12-02 08:32:06 UTC  DONE  all conditions hold
```
