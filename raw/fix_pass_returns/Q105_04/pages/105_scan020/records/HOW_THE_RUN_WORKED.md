# How the run worked: Q105_04_105_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q105_04_105_020

Page: cote 105, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 09:35:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 29 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 29 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

29 places listed.

| by choice | places |
|---|---|
| a letter | 15 |
| mine | 5 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 8 |
| PAGE | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 19 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 17 |
| changed, without a close-up | 1 |
| kept, on a close-up | 12 |
| kept, without a close-up | 1 |

Changed without a close-up: P05 (none (G01 x0.74)).

## The log

```
2026-12-02 09:23:39 UTC  PLACES  places=29 pictures=6 his=0 placed_by_map=36
2026-12-02 09:25:17 UTC  CROP  P02 P02_c01.jpg scan_box=1533,210,2120,353 size=700x171
2026-12-02 09:25:17 UTC  CROP  P04 P04_c01.jpg scan_box=889,444,1397,563 size=700x164
2026-12-02 09:25:17 UTC  CROP  P06 P06_c01.jpg scan_box=1510,770,1646,890 size=700x618
2026-12-02 09:25:17 UTC  CROP  P07 P07_c01.jpg scan_box=288,947,605,1054 size=700x236
2026-12-02 09:25:17 UTC  CROP  P08 P08_c01.jpg scan_box=247,1055,647,1185 size=700x228
2026-12-02 09:25:17 UTC  CROP  P09 P09_c01.jpg scan_box=744,1193,1186,1354 size=700x255
2026-12-02 09:25:18 UTC  CROP  P10 P10_c01.jpg scan_box=1843,1350,2168,1458 size=700x233
2026-12-02 09:25:18 UTC  CROP  P11 P11_c01.jpg scan_box=268,1596,773,1744 size=700x205
2026-12-02 09:25:18 UTC  CROP  P12 P12_c01.jpg scan_box=1811,1559,2175,1664 size=700x202
2026-12-02 09:25:18 UTC  CROP  P13 P13_c01.jpg scan_box=1329,1779,1703,1883 size=700x195
2026-12-02 09:25:18 UTC  CROP  P14 P14_c01.jpg scan_box=619,1994,737,2081 size=700x516
2026-12-02 09:25:18 UTC  CROP  P15 P15_c01.jpg scan_box=1053,2019,1311,2117 size=700x266
2026-12-02 09:25:19 UTC  CROP  P16 P16_c01.jpg scan_box=274,2156,519,2290 size=700x383
2026-12-02 09:25:19 UTC  CROP  P17 P17_c01.jpg scan_box=1018,2146,1105,2220 size=700x595
2026-12-02 09:25:19 UTC  CROP  P18 P18_c01.jpg scan_box=1085,2125,1311,2229 size=700x322
2026-12-02 09:25:19 UTC  CROP  P20 P20_c01.jpg scan_box=1592,2075,1829,2176 size=700x298
2026-12-02 09:25:19 UTC  CROP  P21 P21_c01.jpg scan_box=670,2270,969,2372 size=700x239
2026-12-02 09:25:19 UTC  CROP  P22 P22_c01.jpg scan_box=950,2191,1359,2325 size=700x229
2026-12-02 09:25:20 UTC  CROP  P23 P23_c01.jpg scan_box=1274,2248,1444,2380 size=700x544
2026-12-02 09:25:20 UTC  CROP  P24 P24_c01.jpg scan_box=280,2403,456,2547 size=700x573
2026-12-02 09:25:20 UTC  CROP  P25 P25_c01.jpg scan_box=484,2360,708,2507 size=700x459
2026-12-02 09:25:20 UTC  CROP  P26 P26_c01.jpg scan_box=785,2375,1184,2505 size=700x228
2026-12-02 09:25:20 UTC  CROP  P27 P27_c01.jpg scan_box=1879,2353,2064,2443 size=700x341
2026-12-02 09:25:20 UTC  CROP  P28 P28_c01.jpg scan_box=698,2719,897,2796 size=700x271 on=G06
2026-12-02 09:25:20 UTC  CROP  P31 P31_c01.jpg scan_box=687,2796,937,2890 size=700x263 on=G06
2026-12-02 09:25:21 UTC  CROP  P32 P32_c01.jpg scan_box=945,2746,1379,2837 size=700x147 on=G06
2026-12-02 09:25:21 UTC  CROP  P32 P32_c02.jpg scan_box=1451,2747,1795,2835 size=700x179 on=G06
2026-12-02 09:25:21 UTC  CROP  P37 P37_c01.jpg scan_box=5,778,468,1402 size=519x700 on=page.jpg
2026-12-02 09:25:21 UTC  CROP  P37 P37_c02.jpg scan_box=5,1261,447,1916 size=472x700 on=page.jpg
2026-12-02 09:27:34 UTC  READINGS  places=29 letters=57 seen_sha256=30d13327dcf315580045d576ccc6555e57b8c9cb1d50efab6c653a8fc3e60de4
2026-12-02 09:29:46 UTC  CROP  X01 X01_c01.jpg scan_box=1534,209,2097,361 size=700x189 on=G01
2026-12-02 09:29:46 UTC  CROP  X02 X02_c01.jpg scan_box=555,2360,696,2504 size=685x700 on=G05
2026-12-02 09:29:46 UTC  CROP  P09 P09_c02.jpg scan_box=812,1236,931,1329 size=700x547
2026-12-02 09:31:47 UTC  APPLY  places=29 changed=18 page_sha256=1a3fc544168fb66c74793f6717b492183189e2901b41cccf619ce3c7ea2b1f2a answers_sha256=87f8b6d0680a7f4a4a283ca45ecd0ec6c5a5009ff08ea33fd925476e8acc95b2 unknown_commands=0
2026-12-02 09:31:47 UTC  DONE  all conditions hold
2026-12-02 09:35:19 UTC  DONE  all conditions hold
```
