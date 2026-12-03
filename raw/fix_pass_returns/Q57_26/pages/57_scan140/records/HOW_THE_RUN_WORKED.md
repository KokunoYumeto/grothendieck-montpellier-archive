# How the run worked: Q57_26_57_140

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_26_57_140

Page: cote 57, scan 140. Written by tools/done.py from out/progress.log, 2026-12-03 15:26:54 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 8 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 5 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 11 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:20:28 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=21
2026-12-03 15:21:23 UTC  CROP  P01 P01_c01.jpg scan_box=564,99,759,161 size=700x223
2026-12-03 15:21:24 UTC  CROP  P02 P02_c01.jpg scan_box=1192,119,1398,186 size=700x228
2026-12-03 15:21:24 UTC  CROP  P03 P03_c01.jpg scan_box=799,209,1045,289 size=700x228
2026-12-03 15:21:24 UTC  CROP  P04 P04_c01.jpg scan_box=1130,309,1265,370 size=700x316
2026-12-03 15:21:24 UTC  CROP  P05 P05_c01.jpg scan_box=256,441,391,501 size=700x311
2026-12-03 15:21:25 UTC  CROP  P06 P06_c01.jpg scan_box=818,493,1026,571 size=700x262
2026-12-03 15:21:25 UTC  CROP  P06 P06_c02.jpg scan_box=1120,492,1376,568 size=700x208
2026-12-03 15:21:25 UTC  CROP  P07 P07_c01.jpg scan_box=385,791,648,865 size=700x197
2026-12-03 15:21:25 UTC  CROP  P08 P08_c01.jpg scan_box=1382,781,1562,850 size=700x268
2026-12-03 15:21:25 UTC  CROP  P14 P14_c01.jpg scan_box=389,1112,723,1184 size=700x151
2026-12-03 15:21:26 UTC  CROP  P15 P15_c01.jpg scan_box=713,1183,1024,1298 size=700x259
2026-12-03 15:21:26 UTC  CROP  P16 P16_c01.jpg scan_box=909,1381,1556,1557 size=700x190 on=page.jpg
2026-12-03 15:21:26 UTC  CROP  P17 P17_c01.jpg scan_box=761,1530,1522,1637 size=700x98 on=page.jpg
2026-12-03 15:21:26 UTC  CROP  P18 P18_c01.jpg scan_box=327,1762,645,1868 size=700x233
2026-12-03 15:21:27 UTC  CROP  P19 P19_c01.jpg scan_box=630,1876,827,1951 size=700x266
2026-12-03 15:21:27 UTC  CROP  P20 P20_c01.jpg scan_box=651,1968,895,2023 size=700x158
2026-12-03 15:21:27 UTC  CROP  P21 P21_c01.jpg scan_box=721,2046,797,2098 size=700x479
2026-12-03 15:21:27 UTC  CROP  P22 P22_c01.jpg scan_box=10,447,234,628 size=700x566 on=G02
2026-12-03 15:21:28 UTC  CROP  P22 P22_c02.jpg scan_box=9,556,227,825 size=567x700 on=G02
2026-12-03 15:22:34 UTC  CROP  P07 P07_c02.jpg scan_box=927,779,1095,855 size=700x317
2026-12-03 15:23:45 UTC  READINGS  places=18 letters=36 seen_sha256=825e4f0e438c4cbe4fb37519ac42e91cf33e901105ef7733071a3c455fbe6155
2026-12-03 15:25:36 UTC  CROP  P03 P03_c02.jpg scan_box=698,226,805,274 size=700x314
2026-12-03 15:25:36 UTC  CROP  P17 P17_c02.jpg scan_box=1123,1542,1283,1622 size=700x350
2026-12-03 15:25:36 UTC  CROP  X01 X01_c01.jpg scan_box=572,1093,774,1193 size=700x347 on=G03
2026-12-03 15:25:37 UTC  CROP  X02 X02_c01.jpg scan_box=1221,1829,1414,1895 size=700x239 on=G05
2026-12-03 15:26:54 UTC  APPLY  places=18 changed=8 page_sha256=4340908b58c1ab2666b7a03de69fba3e8ff09c6e2024ccf88fe4c65b2aa10c10 answers_sha256=02223498bded2475dc96b8a76e973cd6886c601188ae1e944625bcf809a35d54 unknown_commands=0
2026-12-03 15:26:54 UTC  DONE  all conditions hold
```
