# How the run worked: Q4_08_4_007

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q4_08_4_007

Page: cote 4, scan 7. Written by tools/done.py from out/progress.log, 2026-12-02 12:19:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 7 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:24:14 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=18
2026-12-02 11:32:27 UTC  CROP  P01 P01_c01.jpg scan_box=688,26,1022,165 size=700x291
2026-12-02 11:32:27 UTC  CROP  P01 P01_c02.jpg scan_box=879,174,1125,266 size=700x262
2026-12-02 11:32:27 UTC  CROP  P02 P02_c01.jpg scan_box=1189,174,1530,238 size=700x131
2026-12-02 11:32:27 UTC  CROP  P03 P03_c01.jpg scan_box=659,310,884,386 size=700x236
2026-12-02 11:32:27 UTC  CROP  P05 P05_c01.jpg scan_box=595,526,923,600 size=700x158
2026-12-02 11:32:28 UTC  CROP  P06 P06_c01.jpg scan_box=958,805,1329,874 size=700x130
2026-12-02 11:32:28 UTC  CROP  P07 P07_c01.jpg scan_box=1345,828,1442,879 size=700x368
2026-12-02 11:32:28 UTC  CROP  P08 P08_c01.jpg scan_box=596,960,820,1027 size=700x209
2026-12-02 11:32:28 UTC  CROP  P09 P09_c01.jpg scan_box=1153,1027,1317,1088 size=700x260
2026-12-02 11:32:28 UTC  CROP  P11 P11_c01.jpg scan_box=1465,1331,1683,1419 size=700x283 on=page.jpg
2026-12-02 11:32:28 UTC  CROP  P12 P12_c01.jpg scan_box=1542,1392,1683,1484 size=700x457 on=page.jpg
2026-12-02 11:32:29 UTC  CROP  P14 P14_c01.jpg scan_box=238,1579,579,1655 size=700x156
2026-12-02 11:32:29 UTC  CROP  P17 P17_c01.jpg scan_box=1045,1838,1352,1963 size=700x285
2026-12-02 11:32:29 UTC  CROP  P18 P18_c01.jpg scan_box=1344,1936,1683,2062 size=700x260 on=page.jpg
2026-12-02 11:32:29 UTC  CROP  P20 P20_c01.jpg scan_box=34,448,213,609 size=700x630 on=page.jpg
2026-12-02 11:32:29 UTC  CROP  P21 P21_c01.jpg scan_box=1325,452,1679,624 size=700x340 on=page.jpg
2026-12-02 11:33:25 UTC  CROP  P05 P05_c02.jpg scan_box=759,496,1075,703 size=700x459
2026-12-02 11:34:22 UTC  READINGS  places=15 letters=26 seen_sha256=6d3e4d1cc9b87e0217d9834f4b764ad588e561f95244461d83ef5f0eac7b19f6
2026-12-02 11:36:06 UTC  CROP  X01 X01_c01.jpg scan_box=1238,1393,1420,1449 size=700x215 on=G04
2026-12-02 11:39:37 UTC  APPLY  places=15 changed=11 page_sha256=948ff07812b951ad180102f5edae00073d6e02f6420c0e1e7d12adb86d46c7e8 answers_sha256=3beda70d54cd0e82bf64a9f5c3e63b3acd8c25916e2ffacc1e57d86daa79ab1a unknown_commands=0
2026-12-02 11:39:37 UTC  DONE  all conditions hold
2026-12-02 12:19:56 UTC  DONE  all conditions hold
```
