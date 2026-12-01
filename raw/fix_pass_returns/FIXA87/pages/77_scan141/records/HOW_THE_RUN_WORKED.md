# How the run worked: FIXA87_77_141

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA87_77_141

Page: cote 77, scan 141. Written by tools/done.py from out/progress.log, 2026-12-01 11:19:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 11:00:29 UTC  PLACES  places=14 pictures=8 his=0 placed_by_map=0
2026-12-01 11:00:54 UTC  CROP  P03 P03_c01.jpg scan_box=1032,143,1648,264 size=700x138 on=page.jpg
2026-12-01 11:00:54 UTC  CROP  P05 P05_c01.jpg scan_box=1021,638,1230,700 size=700x208
2026-12-01 11:00:54 UTC  CROP  P06 P06_c01.jpg scan_box=746,867,840,941 size=700x551
2026-12-01 11:00:54 UTC  CROP  P06 P06_c02.jpg scan_box=1102,870,1409,952 size=700x187
2026-12-01 11:00:54 UTC  CROP  P07 P07_c01.jpg scan_box=666,1105,926,1183 size=700x210
2026-12-01 11:00:55 UTC  CROP  P07 P07_c02.jpg scan_box=925,1099,1119,1183 size=700x303
2026-12-01 11:01:03 UTC  CROP  P07 P07_c03.jpg scan_box=1155,1107,1394,1223 size=700x340
2026-12-01 11:01:03 UTC  CROP  P07 P07_c04.jpg scan_box=648,1198,1152,1347 size=700x207 on=page.jpg
2026-12-01 11:01:04 UTC  CROP  P07 P07_c05.jpg scan_box=1152,1182,1512,1339 size=700x305 on=page.jpg
2026-12-01 11:01:04 UTC  CROP  P08 P08_c01.jpg scan_box=575,1593,832,1710 size=700x319
2026-12-01 11:01:04 UTC  CROP  P09 P09_c01.jpg scan_box=1338,1584,1660,1676 size=700x200
2026-12-01 11:01:04 UTC  CROP  P10 P10_c01.jpg scan_box=659,1688,1287,1814 size=700x140
2026-12-01 11:02:56 UTC  CROP  P11 P11_c01.jpg scan_box=598,1857,883,1929 size=700x177 on=G07
2026-12-01 11:02:56 UTC  CROP  P12 P12_c01.jpg scan_box=846,1933,1083,1998 size=700x192
2026-12-01 11:02:57 UTC  CROP  P13 P13_c01.jpg scan_box=1324,1909,1544,2024 size=700x366
2026-12-01 11:03:04 UTC  CROP  P13 P13_c02.jpg scan_box=362,2050,583,2133 size=700x263
2026-12-01 11:03:04 UTC  CROP  P14 P14_c01.jpg scan_box=385,2220,646,2318 size=700x263 on=G08
2026-12-01 11:03:04 UTC  CROP  P14 P14_c02.jpg scan_box=372,2222,692,2350 size=700x280 on=page.jpg
2026-12-01 11:03:11 UTC  CROP  P14 P14_c03.jpg scan_box=828,2186,1612,2326 size=700x125 on=page.jpg
2026-12-01 11:03:50 UTC  CROP  P11 P11_c02.jpg scan_box=274,1871,429,1934 size=700x285 on=G07
2026-12-01 11:03:50 UTC  CROP  P09 P09_c02.jpg scan_box=1346,1602,1531,1666 size=700x242 on=G06
2026-12-01 11:03:50 UTC  CROP  P08 P08_c02.jpg scan_box=568,1601,751,1694 size=700x356
2026-12-01 11:04:31 UTC  READINGS  places=14 letters=22 seen_sha256=609ae26a78bfc12da158eb57cf243cfe6daa8f987aaaaa9edb8c5220549321dd
2026-12-01 11:05:01 UTC  CROP  P10 P10_c02.jpg scan_box=683,1691,1051,1771 size=700x152 on=G06
2026-12-01 11:05:01 UTC  CROP  P14 P14_c04.jpg scan_box=384,2226,616,2350 size=700x374 on=page.jpg
2026-12-01 11:05:01 UTC  CROP  P13 P13_c03.jpg scan_box=436,2078,575,2129 size=700x257 on=G07
2026-12-01 11:05:38 UTC  CROP  P06 P06_c03.jpg scan_box=608,903,726,968 size=700x386 on=G04
2026-12-01 11:06:30 UTC  APPLY  places=14 changed=6 page_sha256=8630e85519e5be085564d80e796c7989d1978ade74be936a596df0f4bff0928e answers_sha256=fd8722671d1f8f60d4d3a751c7b3fea7e3cbeec73891bb3f6148df18157ada91 unknown_commands=0
2026-12-01 11:06:47 UTC  DONE  all conditions hold
2026-12-01 11:19:25 UTC  DONE  all conditions hold
```
