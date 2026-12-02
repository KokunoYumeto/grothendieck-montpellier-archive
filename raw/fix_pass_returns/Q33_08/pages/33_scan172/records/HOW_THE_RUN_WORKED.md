# How the run worked: Q33_08_33_172

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_08_33_172

Page: cote 33, scan 172. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:48 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 13 |
| mine | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 16 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| changed, without a close-up | 1 |
| kept, on a close-up | 13 |

Changed without a close-up: P26 (none (page)).

## The log

```
2026-12-02 12:04:09 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=25
2026-12-02 12:05:39 UTC  CROP  P01 P01_c01.jpg scan_box=612,80,864,213 size=700x369
2026-12-02 12:05:40 UTC  CROP  P02 P02_c01.jpg scan_box=673,83,814,207 size=700x616
2026-12-02 12:05:40 UTC  CROP  P03 P03_c01.jpg scan_box=999,201,1154,284 size=700x375
2026-12-02 12:05:40 UTC  CROP  P04 P04_c01.jpg scan_box=1148,201,1237,270 size=700x543
2026-12-02 12:05:40 UTC  CROP  P05 P05_c01.jpg scan_box=226,325,365,399 size=700x373
2026-12-02 12:05:40 UTC  CROP  P06 P06_c01.jpg scan_box=233,418,388,499 size=700x366
2026-12-02 12:05:41 UTC  CROP  P08 P08_c01.jpg scan_box=1325,750,1634,851 size=700x229
2026-12-02 12:05:41 UTC  CROP  P09 P09_c01.jpg scan_box=643,904,953,1058 size=700x348
2026-12-02 12:05:41 UTC  CROP  P09 P09_c02.jpg scan_box=1268,867,1467,1008 size=700x496
2026-12-02 12:05:41 UTC  CROP  P10 P10_c01.jpg scan_box=1356,1205,1492,1301 size=700x494
2026-12-02 12:05:41 UTC  CROP  P12 P12_c01.jpg scan_box=887,1351,1681,1458 size=700x94
2026-12-02 12:05:42 UTC  CROP  P13 P13_c01.jpg scan_box=727,1545,830,1632 size=700x591
2026-12-02 12:05:42 UTC  CROP  P14 P14_c01.jpg scan_box=957,1478,1243,1577 size=700x242
2026-12-02 12:05:42 UTC  CROP  P15 P15_c01.jpg scan_box=1380,1498,1533,1592 size=700x430 on=G04
2026-12-02 12:05:42 UTC  CROP  P16 P16_c01.jpg scan_box=230,1689,474,1785 size=700x275 on=G04
2026-12-02 12:05:42 UTC  CROP  P17 P17_c01.jpg scan_box=732,1641,1015,1742 size=700x250 on=G04
2026-12-02 12:05:42 UTC  CROP  P20 P20_c01.jpg scan_box=1063,1724,1288,1823 size=700x308
2026-12-02 12:05:43 UTC  CROP  P21 P21_c01.jpg scan_box=242,1886,482,1979 size=700x271
2026-12-02 12:05:43 UTC  CROP  P22 P22_c01.jpg scan_box=688,1844,880,1928 size=700x306
2026-12-02 12:05:43 UTC  CROP  P23 P23_c01.jpg scan_box=1015,1806,1169,1912 size=700x482
2026-12-02 12:05:43 UTC  CROP  P24 P24_c01.jpg scan_box=1181,2022,1386,2099 size=700x263
2026-12-02 12:05:43 UTC  CROP  P25 P25_c01.jpg scan_box=1381,1980,1543,2096 size=700x501
2026-12-02 12:05:43 UTC  CROP  P27 P27_c01.jpg scan_box=24,94,218,479 size=353x700 on=G01
2026-12-02 12:07:17 UTC  CROP  P07 P07_c01.jpg scan_box=1158,607,1450,696 size=700x213 on=G02
2026-12-02 12:07:17 UTC  CROP  P12 P12_c02.jpg scan_box=1027,1355,1397,1432 size=700x146
2026-12-02 12:08:08 UTC  READINGS  places=22 letters=44 seen_sha256=8279ea03fe301617c4bbfb9524a60bf54f56f84fbebda36e5e3ec6ea696da894
2026-12-02 12:11:59 UTC  APPLY  places=22 changed=10 page_sha256=7e260ea5f8d766f0b94954cd83212a429fe92f05a0817ed63ee60b5d1903c288 answers_sha256=b33ac98835e6635f87df346ea160ec35af278a5f1994b7bb83efc53283984ae3 unknown_commands=0
2026-12-02 12:11:59 UTC  DONE  all conditions hold
2026-12-02 12:13:48 UTC  DONE  all conditions hold
```
