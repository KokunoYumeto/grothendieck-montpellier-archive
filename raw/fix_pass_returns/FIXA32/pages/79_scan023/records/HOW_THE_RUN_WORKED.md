# How the run worked: FIXA32_79_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA32_79_023

Page: cote 79, scan 23. Written by tools/done.py from out/progress.log, 2026-12-01 15:33:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 10:57:36 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=0
2026-12-01 10:58:56 UTC  CROP  P01 P01_c01.jpg scan_box=574,74,761,156 size=700x307
2026-12-01 10:58:58 UTC  CROP  P01 P01_c02.jpg scan_box=894,44,1267,146 size=700x191
2026-12-01 10:59:00 UTC  CROP  P01 P01_c03.jpg scan_box=576,151,963,306 size=700x280 on=page.jpg
2026-12-01 10:59:02 UTC  CROP  P01 P01_c04.jpg scan_box=934,147,1361,509 size=700x593 on=page.jpg
2026-12-01 10:59:04 UTC  CROP  P02 P02_c01.jpg scan_box=477,604,1015,760 size=700x203 on=page.jpg
2026-12-01 10:59:05 UTC  CROP  P02 P02_c02.jpg scan_box=1002,573,1647,772 size=700x216 on=page.jpg
2026-12-01 10:59:08 UTC  CROP  P02 P02_c03.jpg scan_box=823,728,1651,848 size=700x101 on=page.jpg
2026-12-01 10:59:15 UTC  CROP  P02 P02_c04.jpg scan_box=596,839,1639,963 size=700x83 on=page.jpg
2026-12-01 10:59:19 UTC  CROP  P03 P03_c01.jpg scan_box=912,990,1178,1082 size=700x242
2026-12-01 10:59:22 UTC  CROP  P04 P04_c01.jpg scan_box=1389,1101,1658,1202 size=700x263
2026-12-01 10:59:24 UTC  CROP  P05 P05_c01.jpg scan_box=663,1261,958,1368 size=700x254
2026-12-01 10:59:27 UTC  CROP  P06 P06_c01.jpg scan_box=309,1545,615,1638 size=700x213
2026-12-01 10:59:30 UTC  CROP  P07 P07_c01.jpg scan_box=286,1603,987,2022 size=700x418 on=page.jpg
2026-12-01 10:59:32 UTC  CROP  P07 P07_c02.jpg scan_box=855,1575,1611,2010 size=700x403 on=page.jpg
2026-12-01 10:59:32 UTC  CROP  P07 P07_c03.jpg scan_box=290,1954,939,2348 size=700x425 on=page.jpg
2026-12-01 10:59:34 UTC  CROP  P07 P07_c04.jpg scan_box=915,1942,1635,2336 size=700x383 on=page.jpg
2026-12-01 10:59:40 UTC  CROP  P08 P08_c01.jpg scan_box=27,2248,139,2332 size=700x525 on=page.jpg
2026-12-01 10:59:43 UTC  CROP  P09 P09_c01.jpg scan_box=96,215,381,460 size=700x602
2026-12-01 10:59:46 UTC  CROP  P09 P09_c02.jpg scan_box=31,372,270,618 size=680x700
2026-12-01 11:00:51 UTC  READINGS  places=9 letters=16 seen_sha256=186902e64cd3dd067134ca315a4c3b75fe8417d228bfd6e8639759609811283b
2026-12-01 11:01:52 UTC  CROP  P01 P01_c05.jpg scan_box=1308,139,1424,231 size=700x555 on=page.jpg
2026-12-01 11:01:52 UTC  CROP  P01 P01_c06.jpg scan_box=927,302,1317,505 size=700x364 on=page.jpg
2026-12-01 11:01:53 UTC  CROP  P02 P02_c05.jpg scan_box=986,648,1062,728 size=665x700 on=page.jpg
2026-12-01 11:01:53 UTC  CROP  P02 P02_c06.jpg scan_box=835,732,1182,868 size=700x274 on=page.jpg
2026-12-01 11:01:53 UTC  CROP  P07 P07_c05.jpg scan_box=684,1774,1412,1918 size=700x138 on=page.jpg
2026-12-01 11:01:53 UTC  CROP  P09 P09_c03.jpg scan_box=110,394,231,485 size=700x526
2026-12-01 11:04:59 UTC  APPLY  places=9 changed=4 page_sha256=a0a52c5e55f0d247fdc18987eff7452c0312562e414e844e40de9f5d5f15c45a answers_sha256=10f0324dd707c60a3374918e4f3f2a03e8291f482cf9a4e203e8baf137be5642 unknown_commands=0
2026-12-01 11:06:15 UTC  DONE  all conditions hold
2026-12-01 15:33:14 UTC  DONE  all conditions hold
```
