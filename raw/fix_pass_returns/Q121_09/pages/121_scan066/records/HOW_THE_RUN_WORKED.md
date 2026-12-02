# How the run worked: Q121_09_121_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_09_121_066

Page: cote 121, scan 66. Written by tools/done.py from out/progress.log, 2026-12-02 09:12:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 26 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PLAIN | 1 |
| SENSE | 2 |
| STROKE | 14 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 14 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:29:15 UTC  PLACES  places=20 pictures=4 his=0 placed_by_map=17
2026-12-02 08:31:27 UTC  CROP  P01 P01_c01.jpg scan_box=22,887,96,1372 size=107x700 on=G03
2026-12-02 08:31:27 UTC  CROP  P01 P01_c02.jpg scan_box=87,894,225,1337 size=218x700 on=G03
2026-12-02 08:31:27 UTC  CROP  P02 P02_c01.jpg scan_box=305,473,381,879 size=131x700 on=G02
2026-12-02 08:31:27 UTC  CROP  P02 P02_c02.jpg scan_box=315,15,398,490 size=122x700 on=G01
2026-12-02 08:31:27 UTC  CROP  P03 P03_c01.jpg scan_box=414,297,500,773 size=126x700 on=G02
2026-12-02 08:31:28 UTC  CROP  P04 P04_c01.jpg scan_box=506,409,636,789 size=239x700 on=G02
2026-12-02 08:31:28 UTC  CROP  P04 P04_c02.jpg scan_box=504,42,597,300 size=252x700 on=G01
2026-12-02 08:31:28 UTC  CROP  P05 P05_c01.jpg scan_box=376,1006,574,1439 size=320x700 on=G03
2026-12-02 08:31:28 UTC  CROP  P06 P06_c01.jpg scan_box=1489,49,1785,289 size=700x568 on=G01
2026-12-02 08:31:28 UTC  CROP  P07 P07_c01.jpg scan_box=1291,292,1369,374 size=666x700 on=G02
2026-12-02 08:31:28 UTC  CROP  P08 P08_c01.jpg scan_box=1605,292,1890,372 size=700x196 on=G02
2026-12-02 08:31:28 UTC  CROP  P09 P09_c01.jpg scan_box=1881,369,2034,466 size=700x444 on=G02
2026-12-02 08:31:29 UTC  CROP  P10 P10_c01.jpg scan_box=1310,474,1382,543 size=700x671 on=G02
2026-12-02 08:31:29 UTC  CROP  P11 P11_c01.jpg scan_box=1402,479,1641,545 size=700x193 on=G02
2026-12-02 08:31:29 UTC  CROP  P12 P12_c01.jpg scan_box=1966,496,2206,577 size=700x236 on=G02
2026-12-02 08:31:29 UTC  CROP  P13 P13_c01.jpg scan_box=1319,582,1397,665 size=658x700 on=G02
2026-12-02 08:31:29 UTC  CROP  P14 P14_c01.jpg scan_box=1650,569,2000,669 size=700x200 on=G02
2026-12-02 08:31:29 UTC  CROP  P15 P15_c01.jpg scan_box=1441,674,1801,777 size=700x200 on=G02
2026-12-02 08:31:30 UTC  CROP  P16 P16_c01.jpg scan_box=1486,841,1777,944 size=700x248 on=G03
2026-12-02 08:31:30 UTC  CROP  P17 P17_c01.jpg scan_box=1398,1134,1886,1271 size=700x197 on=G03
2026-12-02 08:31:30 UTC  CROP  P17 P17_c02.jpg scan_box=1896,1128,2167,1436 size=616x700 on=G03
2026-12-02 08:31:30 UTC  CROP  P18 P18_c01.jpg scan_box=1482,1382,1690,1536 size=700x518 on=G03
2026-12-02 08:31:30 UTC  CROP  P19 P19_c01.jpg scan_box=1555,1391,1626,1531 size=355x700 on=G03
2026-12-02 08:31:30 UTC  CROP  P20 P20_c01.jpg scan_box=1817,1449,1992,1554 size=700x420 on=G03
2026-12-02 08:32:05 UTC  CROP  P02 P02_c03.jpg scan_box=303,688,370,777 size=527x700 on=G02
2026-12-02 08:32:06 UTC  CROP  P04 P04_c03.jpg scan_box=514,563,589,653 size=583x700 on=G02
2026-12-02 08:32:50 UTC  READINGS  places=20 letters=40 seen_sha256=beb60a7b9c779905f101c446d5f4ae8e7fda42a4f3b69622e18bb5fc706e1b9a
2026-12-02 08:33:48 UTC  CROP  P03 P03_c02.jpg scan_box=420,541,500,647 size=528x700 on=G02
2026-12-02 08:33:48 UTC  CROP  P04 P04_c04.jpg scan_box=565,651,625,763 size=375x700 on=G02
2026-12-02 08:33:48 UTC  CROP  P20 P20_c02.jpg scan_box=1567,1462,1617,1536 size=473x700 on=G03
2026-12-02 08:40:51 UTC  APPLY  places=20 changed=6 page_sha256=d97e6986419e0f44555f28ab451bc60dcd6e2a91aa22e8683b848b4d775cfd41 answers_sha256=c3ebb82732a9314622fc9b6edfaab6f560fcd262491b8e7f3ad74ecd126e96c1 unknown_commands=0
2026-12-02 08:40:51 UTC  DONE  all conditions hold
2026-12-02 09:12:46 UTC  DONE  all conditions hold
```
