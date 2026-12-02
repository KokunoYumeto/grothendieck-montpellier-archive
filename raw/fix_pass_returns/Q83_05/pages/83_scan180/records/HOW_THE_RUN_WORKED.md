# How the run worked: Q83_05_83_180

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_05_83_180

Page: cote 83, scan 180. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 9 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:53 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=20
2026-12-02 12:27:02 UTC  CROP  P01 P01_c01.jpg scan_box=583,99,933,190 size=700x182
2026-12-02 12:27:02 UTC  CROP  P03 P03_c01.jpg scan_box=523,412,1090,518 size=700x131
2026-12-02 12:27:02 UTC  CROP  P05 P05_c01.jpg scan_box=338,700,664,793 size=700x200
2026-12-02 12:27:02 UTC  CROP  P08 P08_c01.jpg scan_box=1451,659,1668,772 size=700x365
2026-12-02 12:27:02 UTC  CROP  P09 P09_c01.jpg scan_box=337,825,522,906 size=700x306
2026-12-02 12:27:03 UTC  CROP  P10 P10_c01.jpg scan_box=573,813,956,894 size=700x148
2026-12-02 12:27:03 UTC  CROP  P11 P11_c01.jpg scan_box=1279,1124,1442,1247 size=700x528
2026-12-02 12:27:03 UTC  CROP  P12 P12_c01.jpg scan_box=631,1254,1196,1412 size=700x196
2026-12-02 12:27:03 UTC  CROP  P14 P14_c01.jpg scan_box=1150,1485,1456,1593 size=700x247
2026-12-02 12:27:04 UTC  CROP  P15 P15_c01.jpg scan_box=586,1639,1207,1741 size=700x115
2026-12-02 12:27:04 UTC  CROP  P15 P15_c02.jpg scan_box=348,1783,720,1873 size=700x169
2026-12-02 12:27:04 UTC  CROP  P16 P16_c01.jpg scan_box=625,1956,793,2041 size=700x354
2026-12-02 12:27:04 UTC  CROP  P16 P16_c02.jpg scan_box=1084,1912,1338,2023 size=700x306
2026-12-02 12:27:04 UTC  CROP  P17 P17_c01.jpg scan_box=1089,2013,1346,2139 size=700x343
2026-12-02 12:27:04 UTC  CROP  P19 P19_c01.jpg scan_box=748,2192,1241,2311 size=700x169
2026-12-02 12:27:05 UTC  CROP  P20 P20_c01.jpg scan_box=1156,2255,1647,2343 size=700x125
2026-12-02 12:27:05 UTC  CROP  P21 P21_c01.jpg scan_box=35,39,601,335 size=700x366 on=page.jpg
2026-12-02 12:27:05 UTC  CROP  P21 P21_c02.jpg scan_box=7,418,578,785 size=700x450 on=page.jpg
2026-12-02 12:28:36 UTC  CROP  P21 P21_c03.jpg scan_box=0,581,474,1012 size=700x636 on=page.jpg
2026-12-02 12:28:36 UTC  CROP  P12 P12_c02.jpg scan_box=839,1255,938,1388 size=521x700
2026-12-02 12:28:36 UTC  CROP  P19 P19_c02.jpg scan_box=887,2212,980,2293 size=700x610
2026-12-02 12:28:37 UTC  CROP  P20 P20_c02.jpg scan_box=1063,2206,1673,2358 size=700x174 on=page.jpg
2026-12-02 12:29:41 UTC  READINGS  places=18 letters=36 seen_sha256=3911c63a5af665ef5486cf6e511e32121487354e0a5db1f23c6cc7fc997c40df
2026-12-02 12:32:41 UTC  CROP  X01 X01_c01.jpg scan_box=590,1430,920,1525 size=700x202 on=G03
2026-12-02 12:35:05 UTC  APPLY  places=18 changed=6 page_sha256=75da53d9b401b3ac906c66ebf4b9c07bb54fbbae3a12ed527c936b68284a932a answers_sha256=57a6cd5810008047e13b92d73760f221c739875a88473c8d50b51e5830223cf7 unknown_commands=0
2026-12-02 12:35:05 UTC  DONE  all conditions hold
2026-12-02 12:57:13 UTC  DONE  all conditions hold
```
