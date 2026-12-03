# How the run worked: Q64_17_64_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_17_64_035

Page: cote 64, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:47 UTC  PLACES  places=13 pictures=7 his=0 placed_by_map=20
2026-12-03 15:41:40 UTC  CROP  P03 P03_c01.jpg scan_box=585,178,957,308 size=700x245
2026-12-03 15:41:40 UTC  CROP  P03 P03_c02.jpg scan_box=1258,166,1480,257 size=700x287
2026-12-03 15:41:41 UTC  CROP  P04 P04_c01.jpg scan_box=269,277,467,336 size=700x209
2026-12-03 15:41:41 UTC  CROP  P05 P05_c01.jpg scan_box=674,319,1038,456 size=700x263
2026-12-03 15:41:41 UTC  CROP  P07 P07_c01.jpg scan_box=1469,419,1554,492 size=700x601
2026-12-03 15:41:42 UTC  CROP  P09 P09_c01.jpg scan_box=962,686,1241,786 size=700x251
2026-12-03 15:41:42 UTC  CROP  P09 P09_c02.jpg scan_box=1372,676,1655,832 size=700x386
2026-12-03 15:41:42 UTC  CROP  P10 P10_c01.jpg scan_box=897,892,1304,971 size=700x136
2026-12-03 15:41:42 UTC  CROP  P10 P10_c02.jpg scan_box=978,1087,1280,1246 size=700x369
2026-12-03 15:41:43 UTC  CROP  P11 P11_c01.jpg scan_box=1161,978,1566,1075 size=700x168
2026-12-03 15:41:43 UTC  CROP  P13 P13_c01.jpg scan_box=609,1409,950,1767 size=667x700
2026-12-03 15:41:43 UTC  CROP  P13 P13_c02.jpg scan_box=1044,1395,1580,1660 size=700x346
2026-12-03 15:41:44 UTC  CROP  P15 P15_c01.jpg scan_box=262,1892,494,1997 size=700x317 on=G06
2026-12-03 15:41:44 UTC  CROP  P16 P16_c01.jpg scan_box=269,1967,589,2066 size=700x217 on=G06
2026-12-03 15:41:44 UTC  CROP  P19 P19_c01.jpg scan_box=1080,2037,1349,2113 size=700x198
2026-12-03 15:41:44 UTC  CROP  P20 P20_c01.jpg scan_box=873,2108,1387,2221 size=700x154
2026-12-03 15:41:45 UTC  CROP  P21 P21_c01.jpg scan_box=11,1581,494,2035 size=700x658 on=page.jpg
2026-12-03 15:41:45 UTC  CROP  P21 P21_c02.jpg scan_box=426,1561,737,2000 size=496x700 on=page.jpg
2026-12-03 15:41:45 UTC  CROP  P21 P21_c03.jpg scan_box=11,1891,642,2290 size=700x443 on=page.jpg
2026-12-03 15:43:41 UTC  READINGS  places=13 letters=25 seen_sha256=4702e904723ba860a666c217349c4b7aa557672d46702a58cddd5b129be37f82
2026-12-03 15:44:44 UTC  CROP  P20 P20_c02.jpg scan_box=254,2146,400,2234 size=700x422
2026-12-03 15:44:45 UTC  CROP  P21 P21_c04.jpg scan_box=27,2162,186,2298 size=700x599
2026-12-03 15:44:45 UTC  CROP  P21 P21_c05.jpg scan_box=589,1763,773,1966 size=634x700 on=G06
2026-12-03 15:47:45 UTC  APPLY  places=13 changed=9 page_sha256=d3280de6100aa01c21776f95859a29eca6468e64e47a9d360005b3e39a54b19f answers_sha256=9ea7b92c835b2a7d55330d273dfafc29c2cfd14305b59b5314bce89fd1bfda45 unknown_commands=0
2026-12-03 15:47:46 UTC  DONE  all conditions hold
2026-12-03 16:04:10 UTC  DONE  all conditions hold
```
