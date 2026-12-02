# How the run worked: Q118_01_118_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_01_118_011

Page: cote 118, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 20:03:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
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
| INK | 1 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:48:31 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=17
2026-12-02 19:49:21 UTC  CROP  P01 P01_c01.jpg scan_box=983,35,1379,113 size=700x138
2026-12-02 19:49:22 UTC  CROP  P01 P01_c02.jpg scan_box=1367,19,1683,103 size=700x186
2026-12-02 19:49:23 UTC  CROP  P02 P02_c01.jpg scan_box=248,275,369,385 size=700x636
2026-12-02 19:49:23 UTC  CROP  P02 P02_c02.jpg scan_box=517,279,750,492 size=700x640
2026-12-02 19:49:24 UTC  CROP  P04 P04_c01.jpg scan_box=467,447,908,537 size=700x143
2026-12-02 19:49:25 UTC  CROP  P06 P06_c01.jpg scan_box=1036,396,1272,526 size=700x386
2026-12-02 19:49:26 UTC  CROP  P06 P06_c02.jpg scan_box=1375,258,1631,435 size=700x484 on=G02
2026-12-02 19:49:27 UTC  CROP  P08 P08_c01.jpg scan_box=1304,405,1695,492 size=700x156
2026-12-02 19:49:28 UTC  CROP  P10 P10_c01.jpg scan_box=679,1077,932,1184 size=700x296
2026-12-02 19:49:30 UTC  CROP  P11 P11_c01.jpg scan_box=261,1353,452,1461 size=700x396
2026-12-02 19:49:31 UTC  CROP  P11 P11_c02.jpg scan_box=522,1330,697,1503 size=700x692
2026-12-02 19:49:31 UTC  CROP  P12 P12_c01.jpg scan_box=1070,1286,1216,1397 size=700x532
2026-12-02 19:49:32 UTC  CROP  P12 P12_c02.jpg scan_box=1359,1262,1499,1453 size=513x700
2026-12-02 19:50:02 UTC  CROP  P06 P06_c03.jpg scan_box=1133,265,1242,355 size=700x578 on=G01
2026-12-02 19:50:03 UTC  CROP  P13 P13_c01.jpg scan_box=454,1599,556,1711 size=638x700
2026-12-02 19:50:03 UTC  CROP  P13 P13_c02.jpg scan_box=674,1582,801,1694 size=700x617
2026-12-02 19:50:04 UTC  CROP  P14 P14_c01.jpg scan_box=634,1745,928,1855 size=700x262 on=G04
2026-12-02 19:50:05 UTC  CROP  P15 P15_c01.jpg scan_box=911,1591,1017,1706 size=645x700 on=G04
2026-12-02 19:50:06 UTC  CROP  P16 P16_c01.jpg scan_box=1052,1533,1141,1641 size=577x700
2026-12-02 19:50:07 UTC  CROP  P16 P16_c02.jpg scan_box=1323,1510,1423,1608 size=700x686
2026-12-02 19:50:08 UTC  CROP  P19 P19_c01.jpg scan_box=530,135,825,284 size=700x354 on=G02
2026-12-02 19:50:08 UTC  CROP  P20 P20_c01.jpg scan_box=536,179,837,289 size=700x256 on=G01
2026-12-02 19:50:59 UTC  READINGS  places=14 letters=27 seen_sha256=f32dcf77a0b5d5b083201c1a9fffb29191e78c4bbaf5d25b712318c624eccf5b
2026-12-02 19:51:36 UTC  CROP  P20 P20_c02.jpg scan_box=1378,25,1815,311 size=700x458 on=page.jpg
2026-12-02 19:51:36 UTC  CROP  P04 P04_c02.jpg scan_box=471,461,721,521 size=700x168
2026-12-02 19:52:46 UTC  APPLY  places=14 changed=8 page_sha256=9687463ccbd5b4adc405a4e54328e15671e5e80a5a090ae79cccc9a85c43fe5f answers_sha256=f7abbe6ef437b1cf6095ab060b80fd8c8cd0fed299df379e062435b926359ac7 unknown_commands=0
2026-12-02 19:52:46 UTC  DONE  all conditions hold
2026-12-02 20:03:57 UTC  DONE  all conditions hold
```
