# How the run worked: P79_12_79_181

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_12_79_181

Page: cote 79, scan 181. Written by tools/done.py from out/progress.log, 2026-12-02 08:20:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:15:25 UTC  PLACES  places=18 pictures=6 his=0 placed_by_map=18
2026-12-02 08:16:59 UTC  CROP  P01 P01_c01.jpg scan_box=1084,46,1359,147 size=700x257
2026-12-02 08:17:00 UTC  CROP  P02 P02_c01.jpg scan_box=1399,77,1672,164 size=700x223
2026-12-02 08:17:00 UTC  CROP  P03 P03_c01.jpg scan_box=706,155,934,233 size=700x239
2026-12-02 08:17:00 UTC  CROP  P04 P04_c01.jpg scan_box=939,123,1157,216 size=700x299
2026-12-02 08:17:00 UTC  CROP  P05 P05_c01.jpg scan_box=1030,231,1105,312 size=648x700
2026-12-02 08:17:00 UTC  CROP  P06 P06_c01.jpg scan_box=1411,230,1492,312 size=691x700
2026-12-02 08:17:01 UTC  CROP  P07 P07_c01.jpg scan_box=701,351,776,417 size=700x616
2026-12-02 08:17:01 UTC  CROP  P08 P08_c01.jpg scan_box=281,413,542,534 size=700x325
2026-12-02 08:17:01 UTC  CROP  P09 P09_c01.jpg scan_box=1307,494,1664,702 size=700x408
2026-12-02 08:17:01 UTC  CROP  P10 P10_c01.jpg scan_box=1038,675,1645,780 size=700x121
2026-12-02 08:17:01 UTC  CROP  P11 P11_c01.jpg scan_box=1129,797,1444,916 size=700x264
2026-12-02 08:17:01 UTC  CROP  P11 P11_c02.jpg scan_box=729,878,905,948 size=700x278
2026-12-02 08:17:02 UTC  CROP  P12 P12_c01.jpg scan_box=378,1261,561,1347 size=700x329
2026-12-02 08:17:02 UTC  CROP  P13 P13_c01.jpg scan_box=508,1306,807,1414 size=700x253
2026-12-02 08:17:02 UTC  CROP  P13 P13_c02.jpg scan_box=883,1294,1088,1405 size=700x379
2026-12-02 08:17:02 UTC  CROP  P14 P14_c01.jpg scan_box=1227,1409,1341,1536 size=628x700
2026-12-02 08:17:02 UTC  CROP  P14 P14_c02.jpg scan_box=512,1509,698,1619 size=700x414
2026-12-02 08:17:02 UTC  CROP  P15 P15_c01.jpg scan_box=1126,1650,1267,1736 size=700x427
2026-12-02 08:17:03 UTC  CROP  P16 P16_c01.jpg scan_box=1154,1838,1271,1907 size=700x413 on=G05
2026-12-02 08:17:03 UTC  CROP  P17 P17_c01.jpg scan_box=291,1968,515,2060 size=700x288
2026-12-02 08:17:03 UTC  CROP  P18 P18_c01.jpg scan_box=579,2089,708,2220 size=689x700
2026-12-02 08:17:03 UTC  CROP  P18 P18_c02.jpg scan_box=749,2083,906,2186 size=700x459
2026-12-02 08:17:03 UTC  CROP  P18 P18_c03.jpg scan_box=1183,2047,1405,2145 size=700x309
2026-12-02 08:18:28 UTC  READINGS  places=18 letters=36 seen_sha256=42470ddcdb23dea348754241b3c352fbc17904a51e652be9df28c40af4d2e69f
2026-12-02 08:19:33 UTC  CROP  P13 P13_c03.jpg scan_box=1382,1237,1662,1386 size=700x372
2026-12-02 08:20:55 UTC  APPLY  places=18 changed=7 page_sha256=61488a76d21b2c9127e97031712fe42dc8b39aa24fa97219eb55e0dcd68c3e03 answers_sha256=9a4a525b81dbe077c71251bc599074c836962ba431753b65855a16bdfddc41b6 unknown_commands=0
2026-12-02 08:20:55 UTC  DONE  all conditions hold
```
