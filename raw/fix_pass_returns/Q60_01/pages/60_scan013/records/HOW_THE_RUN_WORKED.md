# How the run worked: Q60_01_60_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q60_01_60_013

Page: cote 60, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:48:05 UTC  PLACES  places=13 pictures=4 his=0 placed_by_map=13
2026-12-02 12:49:50 UTC  CROP  P01 P01_c01.jpg scan_box=177,76,838,166 size=700x95
2026-12-02 12:49:50 UTC  CROP  P02 P02_c01.jpg scan_box=345,170,440,251 size=700x597
2026-12-02 12:49:50 UTC  CROP  P02 P02_c02.jpg scan_box=953,334,1354,447 size=700x197
2026-12-02 12:49:50 UTC  CROP  P03 P03_c01.jpg scan_box=1195,447,1418,526 size=700x248
2026-12-02 12:49:51 UTC  CROP  P04 P04_c01.jpg scan_box=1002,550,1324,662 size=700x243
2026-12-02 12:49:51 UTC  CROP  P05 P05_c01.jpg scan_box=502,746,737,829 size=700x247
2026-12-02 12:49:51 UTC  CROP  P06 P06_c01.jpg scan_box=314,863,607,975 size=700x268
2026-12-02 12:49:51 UTC  CROP  P07 P07_c01.jpg scan_box=27,1240,119,1328 size=700x670
2026-12-02 12:49:52 UTC  CROP  P07 P07_c02.jpg scan_box=592,1190,890,1326 size=700x319
2026-12-02 12:49:52 UTC  CROP  P08 P08_c01.jpg scan_box=471,1492,717,1565 size=700x208
2026-12-02 12:49:52 UTC  CROP  P09 P09_c01.jpg scan_box=183,1551,751,1638 size=700x107
2026-12-02 12:49:53 UTC  CROP  P09 P09_c02.jpg scan_box=720,1529,1196,1611 size=700x121
2026-12-02 12:49:53 UTC  CROP  P09 P09_c03.jpg scan_box=1173,1486,1660,1612 size=700x181
2026-12-02 12:49:53 UTC  CROP  P10 P10_c01.jpg scan_box=411,1607,544,1705 size=700x516
2026-12-02 12:49:54 UTC  CROP  P10 P10_c02.jpg scan_box=737,1589,1021,1696 size=700x264
2026-12-02 12:49:54 UTC  CROP  P11 P11_c01.jpg scan_box=1181,1792,1490,1895 size=700x233
2026-12-02 12:49:54 UTC  CROP  P11 P11_c02.jpg scan_box=946,1894,1169,1988 size=700x295
2026-12-02 12:49:54 UTC  CROP  P12 P12_c01.jpg scan_box=254,1991,447,2081 size=700x326
2026-12-02 12:49:55 UTC  CROP  P13 P13_c01.jpg scan_box=1329,1979,1646,2067 size=700x194
2026-12-02 12:51:27 UTC  CROP  P05 P05_c02.jpg scan_box=307,753,386,847 size=588x700
2026-12-02 12:51:27 UTC  CROP  P12 P12_c02.jpg scan_box=992,1978,1206,2089 size=700x363
2026-12-02 12:53:00 UTC  READINGS  places=13 letters=25 seen_sha256=2f413a57668fcbc7e2d4e0a3fe7c35d156bc32e59e554e530351dbc94dd568d9
2026-12-02 12:57:26 UTC  APPLY  places=13 changed=7 page_sha256=31affae5cd0f4676232445bcf037af9577eca85b2b077d1c19c90704669b1ca0 answers_sha256=79ffdf6a612d4a0fd4805ff8a3d77a7a7a5365aee40f743d7ce6c84a84164951 unknown_commands=0
2026-12-02 12:57:27 UTC  DONE  all conditions hold
2026-12-02 13:08:26 UTC  DONE  all conditions hold
```
