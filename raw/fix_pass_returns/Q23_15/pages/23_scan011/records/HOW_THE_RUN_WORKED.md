# How the run worked: Q23_15_23_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_15_23_011

Page: cote 23, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 10 |

| confidence | places |
|---|---|
| high | 16 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:47:14 UTC  PLACES  places=22 pictures=4 his=0 placed_by_map=22
2026-12-02 11:48:55 UTC  CROP  P01 P01_c01.jpg scan_box=478,104,594,175 size=700x428
2026-12-02 11:48:55 UTC  CROP  P02 P02_c01.jpg scan_box=756,77,933,174 size=700x384
2026-12-02 11:48:55 UTC  CROP  P04 P04_c01.jpg scan_box=522,176,677,240 size=700x289
2026-12-02 11:48:55 UTC  CROP  P05 P05_c01.jpg scan_box=481,234,648,311 size=700x323
2026-12-02 11:48:55 UTC  CROP  P06 P06_c01.jpg scan_box=540,388,1002,469 size=700x123
2026-12-02 11:48:55 UTC  CROP  P07 P07_c01.jpg scan_box=810,473,1043,591 size=700x355
2026-12-02 11:48:56 UTC  CROP  P09 P09_c01.jpg scan_box=1234,840,1418,928 size=700x335
2026-12-02 11:48:56 UTC  CROP  P10 P10_c01.jpg scan_box=1232,946,1371,1044 size=700x494
2026-12-02 11:48:56 UTC  CROP  P11 P11_c01.jpg scan_box=972,1081,1654,1174 size=700x95
2026-12-02 11:48:56 UTC  CROP  P12 P12_c01.jpg scan_box=390,1173,837,1257 size=700x132
2026-12-02 11:48:56 UTC  CROP  P13 P13_c01.jpg scan_box=1245,1169,1516,1256 size=700x225
2026-12-02 11:48:56 UTC  CROP  P14 P14_c01.jpg scan_box=1220,1229,1383,1277 size=700x206 on=G03
2026-12-02 11:48:56 UTC  CROP  P16 P16_c01.jpg scan_box=692,1234,1261,1313 size=700x97 on=G03
2026-12-02 11:48:57 UTC  CROP  P16 P16_c02.jpg scan_box=1235,1238,1719,1322 size=700x121 on=G03
2026-12-02 11:48:57 UTC  CROP  P18 P18_c01.jpg scan_box=436,1284,799,1361 size=700x148 on=G03
2026-12-02 11:48:57 UTC  CROP  P19 P19_c01.jpg scan_box=725,1266,1244,1383 size=700x158
2026-12-02 11:48:57 UTC  CROP  P19 P19_c02.jpg scan_box=1198,1273,1724,1349 size=700x101
2026-12-02 11:48:57 UTC  CROP  P20 P20_c01.jpg scan_box=723,1809,880,1909 size=700x446 on=G04
2026-12-02 11:48:57 UTC  CROP  P21 P21_c01.jpg scan_box=874,1815,994,1906 size=700x531 on=G04
2026-12-02 11:48:58 UTC  CROP  P23 P23_c01.jpg scan_box=1291,1813,1397,1893 size=700x528 on=G04
2026-12-02 11:48:58 UTC  CROP  P24 P24_c01.jpg scan_box=1448,2050,1690,2148 size=700x283
2026-12-02 11:48:58 UTC  CROP  P25 P25_c01.jpg scan_box=43,1072,385,1346 size=700x561 on=G02
2026-12-02 11:51:16 UTC  READINGS  places=22 letters=43 seen_sha256=350cbcfd080cef07cea438c48e7c6ee97ea92159997007cfa198998b216ec8a6
2026-12-02 11:53:29 UTC  CROP  P19 P19_c03.jpg scan_box=419,1375,924,1485 size=700x152
2026-12-02 11:53:30 UTC  CROP  P25 P25_c02.jpg scan_box=44,1149,368,1335 size=700x402 on=G02
2026-12-02 11:56:59 UTC  APPLY  places=22 changed=11 page_sha256=605f85e3426b8542b88a4ba18ffb39d5bc5ade67a1b897fbd7a0eac0540c1439 answers_sha256=34c9a03cdc9ed046f3d82f5d203cf606490cf537d33babb34a30c9c44f9da431 unknown_commands=0
2026-12-02 11:56:59 UTC  DONE  all conditions hold
2026-12-02 12:17:14 UTC  DONE  all conditions hold
```
