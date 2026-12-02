# How the run worked: Q85_05_85_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_05_85_029

Page: cote 85, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 12:35:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 7 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 14 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:15:55 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=24
2026-12-02 12:17:07 UTC  CROP  P04 P04_c01.jpg scan_box=839,398,1231,491 size=700x166
2026-12-02 12:17:07 UTC  CROP  P05 P05_c01.jpg scan_box=1267,414,1517,479 size=700x182
2026-12-02 12:17:08 UTC  CROP  P06 P06_c01.jpg scan_box=468,597,711,657 size=700x173
2026-12-02 12:17:08 UTC  CROP  P07 P07_c01.jpg scan_box=563,663,971,757 size=700x161
2026-12-02 12:17:08 UTC  CROP  P07 P07_c02.jpg scan_box=1116,659,1600,758 size=700x143
2026-12-02 12:17:08 UTC  CROP  P08 P08_c01.jpg scan_box=645,1020,1248,1165 size=700x168
2026-12-02 12:17:08 UTC  CROP  P10 P10_c01.jpg scan_box=310,1389,480,1442 size=700x218
2026-12-02 12:17:09 UTC  CROP  P11 P11_c01.jpg scan_box=290,1431,691,1512 size=700x141
2026-12-02 12:17:09 UTC  CROP  P13 P13_c01.jpg scan_box=971,1362,1658,1497 size=700x138
2026-12-02 12:17:09 UTC  CROP  P14 P14_c01.jpg scan_box=853,1633,1173,1694 size=700x133
2026-12-02 12:17:09 UTC  CROP  P15 P15_c01.jpg scan_box=401,1701,509,1760 size=700x382
2026-12-02 12:17:09 UTC  CROP  P16 P16_c01.jpg scan_box=866,1634,1167,1739 size=700x244
2026-12-02 12:17:10 UTC  CROP  P17 P17_c01.jpg scan_box=555,1720,1080,1797 size=700x103
2026-12-02 12:17:10 UTC  CROP  P18 P18_c01.jpg scan_box=303,1868,945,1944 size=700x83
2026-12-02 12:17:10 UTC  CROP  P19 P19_c01.jpg scan_box=313,1939,494,2002 size=700x244
2026-12-02 12:17:10 UTC  CROP  P20 P20_c01.jpg scan_box=1531,1930,1646,1990 size=700x365
2026-12-02 12:17:10 UTC  CROP  P20 P20_c02.jpg scan_box=308,2006,468,2103 size=700x424
2026-12-02 12:17:10 UTC  CROP  P21 P21_c01.jpg scan_box=1317,1993,1555,2067 size=700x218
2026-12-02 12:17:11 UTC  CROP  P22 P22_c01.jpg scan_box=1260,2092,1646,2170 size=700x141
2026-12-02 12:17:11 UTC  CROP  P24 P24_c01.jpg scan_box=1372,2264,1577,2336 size=700x246
2026-12-02 12:18:29 UTC  READINGS  places=18 letters=36 seen_sha256=0cb13918f5bbf309032e7a40d722840d7642e7ef3005dea7fec5313d25cf62ee
2026-12-02 12:19:42 UTC  CROP  X01 X01_c01.jpg scan_box=849,413,993,485 size=700x350 on=G02
2026-12-02 12:19:42 UTC  CROP  P13 P13_c02.jpg scan_box=979,1363,1249,1417 size=700x140
2026-12-02 12:21:36 UTC  APPLY  places=18 changed=9 page_sha256=c55e7c64ffa74997afead5a20b3ce36c9959cd6ebfe3aa513183b3f94bf9cd5a answers_sha256=77627c5567cb94ca0064c1b91987d976d589366c2270678992a349c79861fc17 unknown_commands=0
2026-12-02 12:21:37 UTC  DONE  all conditions hold
2026-12-02 12:35:11 UTC  DONE  all conditions hold
```
