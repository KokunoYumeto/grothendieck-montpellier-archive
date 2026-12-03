# How the run worked: Q29_28_29_185

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_28_29_185

Page: cote 29, scan 185. Written by tools/done.py from out/progress.log, 2026-12-03 15:00:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 31 place pictures, 4 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

31 places listed.

| by choice | places |
|---|---|
| a letter | 22 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SKELETON | 6 |
| STROKE | 17 |

| confidence | places |
|---|---|
| high | 24 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 24 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:50:50 UTC  PLACES  places=31 pictures=4 his=4 placed_by_map=38
2026-12-03 14:52:29 UTC  CROP  P02 P02_c01.jpg scan_box=943,153,1135,235 size=700x299
2026-12-03 14:52:29 UTC  CROP  P03 P03_c01.jpg scan_box=1362,152,1617,255 size=700x283
2026-12-03 14:52:29 UTC  CROP  P04 P04_c01.jpg scan_box=747,250,995,343 size=700x262
2026-12-03 14:52:30 UTC  CROP  P07 P07_c01.jpg scan_box=1372,324,1678,382 size=700x133
2026-12-03 14:52:30 UTC  CROP  P09 P09_c01.jpg scan_box=675,433,864,515 size=700x304
2026-12-03 14:52:30 UTC  CROP  P10 P10_c01.jpg scan_box=110,550,216,643 size=700x614 on=G02
2026-12-03 14:52:30 UTC  CROP  P11 P11_c01.jpg scan_box=332,542,605,631 size=700x228
2026-12-03 14:52:30 UTC  CROP  P12 P12_c01.jpg scan_box=861,523,1146,599 size=700x187
2026-12-03 14:52:31 UTC  CROP  P13 P13_c01.jpg scan_box=483,680,886,756 size=700x132
2026-12-03 14:52:31 UTC  CROP  P16 P16_c01.jpg scan_box=712,851,1026,964 size=700x252
2026-12-03 14:52:31 UTC  CROP  P17 P17_c01.jpg scan_box=420,1103,706,1195 size=700x225
2026-12-03 14:52:31 UTC  CROP  P19 P19_c01.jpg scan_box=1209,1148,1540,1222 size=700x156
2026-12-03 14:52:31 UTC  CROP  P20 P20_c01.jpg scan_box=1321,1223,1529,1315 size=700x310
2026-12-03 14:52:31 UTC  CROP  P21 P21_c01.jpg scan_box=887,1415,1081,1513 size=700x354
2026-12-03 14:52:32 UTC  CROP  P23 P23_c01.jpg scan_box=491,1536,663,1626 size=700x366
2026-12-03 14:53:02 UTC  CROP  P24 P24_c01.jpg scan_box=1073,1714,1393,1815 size=700x221
2026-12-03 14:53:02 UTC  CROP  P25 P25_c01.jpg scan_box=1249,1602,1654,1712 size=700x190 on=G04
2026-12-03 14:53:03 UTC  CROP  P26 P26_c01.jpg scan_box=553,1834,941,1916 size=700x148 on=G04
2026-12-03 14:53:03 UTC  CROP  P27 P27_c01.jpg scan_box=851,1907,1114,1981 size=700x197 on=G04
2026-12-03 14:53:03 UTC  CROP  P29 P29_c01.jpg scan_box=1376,1869,1675,1964 size=700x222
2026-12-03 14:53:03 UTC  CROP  P30 P30_c01.jpg scan_box=355,2016,537,2070 size=700x208
2026-12-03 14:53:03 UTC  CROP  P31 P31_c01.jpg scan_box=536,1998,839,2057 size=700x136
2026-12-03 14:53:04 UTC  CROP  P32 P32_c01.jpg scan_box=871,1953,1324,2054 size=700x156
2026-12-03 14:53:04 UTC  CROP  P33 P33_c01.jpg scan_box=368,2072,450,2130 size=700x495
2026-12-03 14:53:04 UTC  CROP  P34 P34_c01.jpg scan_box=511,2051,743,2126 size=700x226
2026-12-03 14:53:04 UTC  CROP  P35 P35_c01.jpg scan_box=1146,1998,1349,2086 size=700x303
2026-12-03 14:53:04 UTC  CROP  P36 P36_c01.jpg scan_box=810,2086,1120,2144 size=700x131
2026-12-03 14:53:05 UTC  CROP  P37 P37_c01.jpg scan_box=1181,2079,1437,2144 size=700x178
2026-12-03 14:53:05 UTC  CROP  P38 P38_c01.jpg scan_box=1503,2074,1559,2139 size=603x700
2026-12-03 14:54:52 UTC  READINGS  places=31 letters=62 seen_sha256=d1fa7690c8a52b04f416c703f67ff6d93e545174291f12fbee02838d12f72467
2026-12-03 14:57:24 UTC  CROP  P19 P19_c02.jpg scan_box=1212,1251,1317,1305 size=700x360
2026-12-03 14:57:24 UTC  CROP  P27 P27_c02.jpg scan_box=616,1909,916,1982 size=700x170 on=G04
2026-12-03 14:57:24 UTC  CROP  P25 P25_c02.jpg scan_box=1306,1684,1540,1806 size=700x365 on=G04
2026-12-03 14:57:25 UTC  CROP  X01 X01_c01.jpg scan_box=312,1557,573,1640 size=700x223 on=G03
2026-12-03 14:57:25 UTC  CROP  X02 X02_c01.jpg scan_box=614,2107,786,2147 size=700x163 on=G04
2026-12-03 14:58:28 UTC  CROP  P02 P02_c02.jpg scan_box=799,147,1384,240 size=700x111
2026-12-03 15:00:57 UTC  APPLY  places=31 changed=5 page_sha256=963dd7b9fb03cb641de1dea9a9026d5415866f52081afcd6f198d98efb74093d answers_sha256=d333cb25dbab07a37be8a3c68c35674d26885fa2194a56d3aea0db6c6e446c05 unknown_commands=0
2026-12-03 15:00:57 UTC  DONE  all conditions hold
```
