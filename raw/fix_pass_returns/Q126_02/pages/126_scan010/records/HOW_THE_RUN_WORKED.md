# How the run worked: Q126_02_126_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q126_02_126_010

Page: cote 126, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:30:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 9 |
| PAGE | 3 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 5 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:11:03 UTC  PLACES  places=21 pictures=6 his=0 placed_by_map=28
2026-12-02 12:12:35 UTC  CROP  P01 P01_c01.jpg scan_box=310,136,435,217 size=700x454
2026-12-02 12:12:35 UTC  CROP  P02 P02_c01.jpg scan_box=602,56,942,153 size=700x200
2026-12-02 12:12:35 UTC  CROP  P03 P03_c01.jpg scan_box=219,225,280,305 size=534x700
2026-12-02 12:12:35 UTC  CROP  P05 P05_c01.jpg scan_box=353,194,907,279 size=700x107
2026-12-02 12:12:36 UTC  CROP  P06 P06_c01.jpg scan_box=921,233,1177,298 size=700x178
2026-12-02 12:12:36 UTC  CROP  P07 P07_c01.jpg scan_box=505,277,1012,333 size=700x77
2026-12-02 12:12:36 UTC  CROP  P10 P10_c01.jpg scan_box=1413,422,1559,514 size=700x441
2026-12-02 12:12:36 UTC  CROP  P11 P11_c01.jpg scan_box=259,499,339,568 size=700x604
2026-12-02 12:12:37 UTC  CROP  P12 P12_c01.jpg scan_box=270,560,902,624 size=700x71
2026-12-02 12:12:37 UTC  CROP  P14 P14_c01.jpg scan_box=932,576,1404,680 size=700x154
2026-12-02 12:12:37 UTC  CROP  P15 P15_c01.jpg scan_box=205,711,370,809 size=700x416 on=G03
2026-12-02 12:12:37 UTC  CROP  P16 P16_c01.jpg scan_box=608,795,1119,916 size=700x166
2026-12-02 12:12:38 UTC  CROP  P17 P17_c01.jpg scan_box=421,914,811,1105 size=700x343
2026-12-02 12:12:38 UTC  CROP  P18 P18_c01.jpg scan_box=609,1284,910,1606 size=654x700
2026-12-02 12:12:38 UTC  CROP  P19 P19_c01.jpg scan_box=543,1626,1067,1734 size=700x144
2026-12-02 12:12:38 UTC  CROP  P20 P20_c01.jpg scan_box=1126,1615,1438,1710 size=700x213
2026-12-02 12:12:38 UTC  CROP  P21 P21_c01.jpg scan_box=465,1743,769,1843 size=700x230
2026-12-02 12:12:39 UTC  CROP  P22 P22_c01.jpg scan_box=848,1735,1073,1804 size=700x215
2026-12-02 12:12:39 UTC  CROP  P23 P23_c01.jpg scan_box=1251,1712,1330,1789 size=700x682
2026-12-02 12:12:39 UTC  CROP  P26 P26_c01.jpg scan_box=751,1872,926,1927 size=700x220
2026-12-02 12:12:40 UTC  CROP  P27 P27_c01.jpg scan_box=1333,1926,1623,2015 size=700x215
2026-12-02 12:13:54 UTC  CROP  P18 P18_c02.jpg scan_box=796,1289,908,1371 size=700x512
2026-12-02 12:13:54 UTC  CROP  P19 P19_c02.jpg scan_box=691,1653,879,1730 size=700x287
2026-12-02 12:14:43 UTC  READINGS  places=21 letters=42 seen_sha256=825fe0ae5977d065cbfa670851e2e73a86593f15619156a7dcb7046eb40603d4
2026-12-02 12:15:49 UTC  CROP  X01 X01_c01.jpg scan_box=1137,158,1264,222 size=700x353 on=G01
2026-12-02 12:15:50 UTC  CROP  P09 P09_c01.jpg scan_box=1234,444,1366,521 size=700x408
2026-12-02 12:19:00 UTC  APPLY  places=21 changed=9 page_sha256=39efa654519c6cf1349b688e18d93501e4cfef306004bc7d7af1daea96b80247 answers_sha256=b9d7ddfae641c03954e08883e33fca1300cfeb5d4c74d5acd0f0956b51a79e1c unknown_commands=0
2026-12-02 12:19:00 UTC  DONE  all conditions hold
2026-12-02 12:30:12 UTC  APPLY  places=21 changed=9 page_sha256=18937130462cda0dee41ef3768e8cd167c2743d9a6508b48f42e7c7ec7c4483e answers_sha256=95f4bff881f0a1a642c4da642ac95e19485c0e9171fd0817200add91e5c53f46 unknown_commands=0
2026-12-02 12:30:12 UTC  DONE  all conditions hold
2026-12-02 12:30:49 UTC  DONE  all conditions hold
```
