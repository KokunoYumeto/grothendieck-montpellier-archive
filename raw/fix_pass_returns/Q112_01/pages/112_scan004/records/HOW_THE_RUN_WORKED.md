# How the run worked: Q112_01_112_004

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q112_01_112_004

Page: cote 112, scan 4. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 23 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 2 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 16 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:33:27 UTC  PLACES  places=20 pictures=3 his=0 placed_by_map=21
2026-12-02 12:34:53 UTC  CROP  P01 P01_c01.jpg scan_box=313,82,781,241 size=700x238
2026-12-02 12:34:53 UTC  CROP  P02 P02_c01.jpg scan_box=307,225,841,345 size=700x157
2026-12-02 12:34:54 UTC  CROP  P03 P03_c01.jpg scan_box=387,395,636,503 size=700x304
2026-12-02 12:34:54 UTC  CROP  P04 P04_c01.jpg scan_box=414,504,689,632 size=700x326
2026-12-02 12:34:54 UTC  CROP  P04 P04_c02.jpg scan_box=793,496,1104,613 size=700x263
2026-12-02 12:34:54 UTC  CROP  P05 P05_c01.jpg scan_box=1485,491,1753,644 size=700x400
2026-12-02 12:34:54 UTC  CROP  P06 P06_c01.jpg scan_box=543,703,785,781 size=700x226
2026-12-02 12:34:54 UTC  CROP  P07 P07_c01.jpg scan_box=956,671,1413,786 size=700x176
2026-12-02 12:34:55 UTC  CROP  P09 P09_c01.jpg scan_box=1520,791,1763,888 size=700x279
2026-12-02 12:34:55 UTC  CROP  P10 P10_c01.jpg scan_box=586,979,1053,1130 size=700x226
2026-12-02 12:34:55 UTC  CROP  P10 P10_c02.jpg scan_box=1628,920,1778,1040 size=700x560
2026-12-02 12:35:44 UTC  CROP  P11 P11_c01.jpg scan_box=93,1220,493,1636 size=673x700 on=page.jpg
2026-12-02 12:35:44 UTC  CROP  P12 P12_c01.jpg scan_box=912,1238,1434,1378 size=700x188
2026-12-02 12:35:44 UTC  CROP  P13 P13_c01.jpg scan_box=1082,1403,1268,1533 size=700x489
2026-12-02 12:35:44 UTC  CROP  P14 P14_c01.jpg scan_box=589,1441,746,1580 size=700x620
2026-12-02 12:35:44 UTC  CROP  P16 P16_c01.jpg scan_box=1339,1555,1486,1674 size=700x567
2026-12-02 12:35:45 UTC  CROP  P17 P17_c01.jpg scan_box=1687,1547,2084,1656 size=700x192
2026-12-02 12:35:45 UTC  CROP  P18 P18_c01.jpg scan_box=1693,1666,1818,1780 size=700x638
2026-12-02 12:35:45 UTC  CROP  P19 P19_c01.jpg scan_box=1696,1713,2063,1847 size=700x256
2026-12-02 12:35:45 UTC  CROP  P20 P20_c01.jpg scan_box=280,1755,514,1989 size=700x700 on=page.jpg
2026-12-02 12:35:45 UTC  CROP  P21 P21_c01.jpg scan_box=514,1630,836,1937 size=700x667 on=page.jpg
2026-12-02 12:37:09 UTC  CROP  P19 P19_c02.jpg scan_box=1812,1715,1942,1820 size=700x565
2026-12-02 12:37:09 UTC  CROP  P02 P02_c02.jpg scan_box=565,225,841,345 size=700x304
2026-12-02 12:38:00 UTC  READINGS  places=20 letters=40 seen_sha256=0dcdccca0a4a4a48645007fd1e5f1c041d4389e7b95e2e7174635d3eac702283
2026-12-02 12:40:07 UTC  CROP  P20 P20_c02.jpg scan_box=535,1641,826,1901 size=700x625 on=page.jpg
2026-12-02 12:40:08 UTC  CROP  P21 P21_c02.jpg scan_box=290,1755,483,1958 size=666x700 on=page.jpg
2026-12-02 12:42:35 UTC  APPLY  places=20 changed=12 page_sha256=24c23e57de4a3e5fc8308f81807fd517cf57b8b21ee36252045a09ce13dc17e6 answers_sha256=725a3e835f4457058a85b1bca5080c82336f4e5e7dca915fbd679537b7f2997a unknown_commands=0
2026-12-02 12:42:35 UTC  DONE  all conditions hold
2026-12-02 13:09:28 UTC  DONE  all conditions hold
```
