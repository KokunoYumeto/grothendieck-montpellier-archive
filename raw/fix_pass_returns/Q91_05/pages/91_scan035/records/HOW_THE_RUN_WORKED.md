# How the run worked: Q91_05_91_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_05_91_035

Page: cote 91, scan 35. Written by tools/done.py from out/progress.log, 2026-12-02 12:18:08 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:46 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=24
2026-12-02 11:40:48 UTC  CROP  P01 P01_c01.jpg scan_box=118,124,511,540 size=661x700
2026-12-02 11:40:48 UTC  CROP  P07 P07_c01.jpg scan_box=1421,690,1605,764 size=700x282 on=G02
2026-12-02 11:40:48 UTC  CROP  P09 P09_c01.jpg scan_box=1216,729,1653,825 size=700x154
2026-12-02 11:40:49 UTC  CROP  P12 P12_c01.jpg scan_box=1393,1096,1613,1221 size=700x398
2026-12-02 11:40:49 UTC  CROP  P13 P13_c01.jpg scan_box=255,1430,334,1512 size=674x700
2026-12-02 11:40:49 UTC  CROP  P14 P14_c01.jpg scan_box=1450,1423,1613,1497 size=700x318
2026-12-02 11:40:49 UTC  CROP  P17 P17_c01.jpg scan_box=764,1502,939,1579 size=700x308
2026-12-02 11:40:49 UTC  CROP  P21 P21_c01.jpg scan_box=582,1700,1105,1790 size=700x120
2026-12-02 11:40:49 UTC  CROP  P23 P23_c01.jpg scan_box=1269,1810,1601,1896 size=700x181
2026-12-02 11:40:50 UTC  CROP  P24 P24_c01.jpg scan_box=613,2051,1071,2146 size=700x145
2026-12-02 11:40:50 UTC  CROP  X01 X01_c01.jpg scan_box=1226,207,1491,299 size=700x243 on=G01
2026-12-02 11:40:50 UTC  CROP  X02 X02_c01.jpg scan_box=1311,1528,1622,1615 size=700x196 on=G04
2026-12-02 11:40:50 UTC  CROP  X03 X03_c01.jpg scan_box=471,1808,749,1895 size=700x219 on=G04
2026-12-02 11:42:16 UTC  READINGS  places=10 letters=19 seen_sha256=c0386bfe43a010124f4091a30ff960267d7d51c5b5452937fe8fc0ec332ddb66
2026-12-02 11:45:21 UTC  CROP  X04 X04_c01.jpg scan_box=1321,1146,1589,1234 size=700x230 on=G03
2026-12-02 11:45:22 UTC  CROP  X05 X05_c01.jpg scan_box=677,1165,865,1256 size=700x339 on=G03
2026-12-02 11:47:35 UTC  APPLY  places=10 changed=11 page_sha256=a7ccb322505e6f29d345e8e37d2eac9954a959689adacfaa4bdfa534aaf12e5b answers_sha256=63d8b0f917993a864b2e9a08398496c1e7926f971df62923890033dac7e5e2ef unknown_commands=0
2026-12-02 11:47:35 UTC  DONE  all conditions hold
2026-12-02 12:18:08 UTC  DONE  all conditions hold
```
