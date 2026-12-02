# How the run worked: Q161x6_02_161-6_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q161x6_02_161-6_013

Page: cote 161-6, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:17 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:39 UTC  PLACES  places=12 pictures=7 his=0 placed_by_map=12
2026-12-02 12:37:46 UTC  CROP  P01 P01_c01.jpg scan_box=104,22,467,122 size=700x193
2026-12-02 12:37:46 UTC  CROP  P01 P01_c02.jpg scan_box=493,34,905,152 size=700x200
2026-12-02 12:37:46 UTC  CROP  P03 P03_c01.jpg scan_box=465,412,705,502 size=700x262
2026-12-02 12:37:47 UTC  CROP  P03 P03_c02.jpg scan_box=799,422,1010,503 size=700x269
2026-12-02 12:37:47 UTC  CROP  P04 P04_c01.jpg scan_box=589,741,891,904 size=700x378 on=G03
2026-12-02 12:37:47 UTC  CROP  P04 P04_c02.jpg scan_box=116,828,420,1065 size=700x546 on=G04
2026-12-02 12:37:48 UTC  CROP  P05 P05_c01.jpg scan_box=1024,821,1496,1013 size=700x285 on=G04
2026-12-02 12:37:48 UTC  CROP  P05 P05_c02.jpg scan_box=1403,1022,1690,1124 size=700x249 on=G04
2026-12-02 12:37:48 UTC  CROP  P06 P06_c01.jpg scan_box=799,1096,1028,1245 size=700x455 on=G05
2026-12-02 12:37:48 UTC  CROP  P06 P06_c02.jpg scan_box=1231,1162,1467,1240 size=700x231 on=G05
2026-12-02 12:37:48 UTC  CROP  P07 P07_c01.jpg scan_box=477,1192,687,1264 size=700x240 on=G05
2026-12-02 12:37:49 UTC  CROP  P08 P08_c01.jpg scan_box=457,1266,690,1375 size=700x327 on=G05
2026-12-02 12:37:49 UTC  CROP  P08 P08_c02.jpg scan_box=718,1261,1260,1371 size=700x142 on=G05
2026-12-02 12:37:49 UTC  CROP  P09 P09_c01.jpg scan_box=1020,1404,1526,1495 size=700x126 on=G06
2026-12-02 12:37:49 UTC  CROP  P09 P09_c02.jpg scan_box=1085,1487,1293,1565 size=700x262 on=G06
2026-12-02 12:37:50 UTC  CROP  P10 P10_c01.jpg scan_box=628,1615,1124,1794 size=700x253 on=G06
2026-12-02 12:37:50 UTC  CROP  P11 P11_c01.jpg scan_box=630,1794,1046,1973 size=700x301
2026-12-02 12:37:50 UTC  CROP  P11 P11_c02.jpg scan_box=1078,1791,1500,1975 size=700x305
2026-12-02 12:37:50 UTC  CROP  P12 P12_c01.jpg scan_box=1036,2047,1535,2181 size=700x188
2026-12-02 12:37:51 UTC  CROP  P12 P12_c02.jpg scan_box=0,2022,542,2180 size=700x204 on=page.jpg
2026-12-02 12:37:51 UTC  CROP  P12 P12_c03.jpg scan_box=921,1949,1524,2053 size=700x121
2026-12-02 12:37:51 UTC  CROP  P13 P13_c01.jpg scan_box=998,545,1631,615 size=700x77 on=G03
2026-12-02 12:37:52 UTC  CROP  P13 P13_c02.jpg scan_box=1057,609,1679,712 size=700x116 on=G03
2026-12-02 12:40:05 UTC  READINGS  places=12 letters=23 seen_sha256=963db605afb2e09e437318a6c12cc093df140224eaa17b4a0c91b9d419e01460
2026-12-02 12:43:33 UTC  APPLY  places=12 changed=7 page_sha256=87b6d1d9db885002c89556ca734da95f6242630e57a2a491a325ed428779eae0 answers_sha256=6adf829a08c1fe5d830bbf279145eec1b4eaec4c5321a384ce1e0c51f012c94d unknown_commands=0
2026-12-02 12:43:33 UTC  DONE  all conditions hold
2026-12-02 12:56:17 UTC  DONE  all conditions hold
```
