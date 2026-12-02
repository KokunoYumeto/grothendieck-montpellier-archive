# How the run worked: Q117_03_117_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q117_03_117_010

Page: cote 117, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 19:41:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 7 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 13 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:34:22 UTC  PLACES  places=19 pictures=6 his=0 placed_by_map=23
2026-12-02 19:35:47 UTC  CROP  P02 P02_c01.jpg scan_box=523,228,844,330 size=700x222
2026-12-02 19:35:47 UTC  CROP  P04 P04_c01.jpg scan_box=362,457,909,580 size=700x157 on=G01
2026-12-02 19:35:48 UTC  CROP  P05 P05_c01.jpg scan_box=462,822,600,911 size=700x451
2026-12-02 19:35:48 UTC  CROP  P06 P06_c01.jpg scan_box=260,932,336,990 size=700x534
2026-12-02 19:35:49 UTC  CROP  P07 P07_c01.jpg scan_box=964,854,1046,981 size=452x700
2026-12-02 19:35:49 UTC  CROP  P12 P12_c01.jpg scan_box=791,1309,1025,1418 size=700x326
2026-12-02 19:35:50 UTC  CROP  P13 P13_c01.jpg scan_box=1345,1267,1635,1372 size=700x253
2026-12-02 19:35:51 UTC  CROP  P14 P14_c01.jpg scan_box=806,1447,1016,1517 size=700x233
2026-12-02 19:35:51 UTC  CROP  P15 P15_c01.jpg scan_box=1089,1407,1289,1541 size=700x469
2026-12-02 19:35:52 UTC  CROP  P16 P16_c01.jpg scan_box=362,1618,540,1705 size=700x342
2026-12-02 19:35:52 UTC  CROP  P17 P17_c01.jpg scan_box=512,1557,693,1694 size=700x530
2026-12-02 19:35:53 UTC  CROP  P18 P18_c01.jpg scan_box=871,1726,1144,1853 size=700x326
2026-12-02 19:35:53 UTC  CROP  P19 P19_c01.jpg scan_box=425,1948,834,2070 size=700x209
2026-12-02 19:35:54 UTC  CROP  P21 P21_c01.jpg scan_box=1078,2217,1278,2297 size=700x280
2026-12-02 19:35:54 UTC  CROP  P25 P25_c01.jpg scan_box=39,1121,487,1464 size=700x536 on=page.jpg
2026-12-02 19:35:55 UTC  CROP  P26 P26_c01.jpg scan_box=15,1623,447,2198 size=526x700 on=page.jpg
2026-12-02 19:35:55 UTC  CROP  P26 P26_c02.jpg scan_box=295,1496,710,1915 size=693x700 on=page.jpg
2026-12-02 19:35:56 UTC  CROP  P27 P27_c01.jpg scan_box=7,2194,239,2342 size=700x447 on=page.jpg
2026-12-02 19:37:18 UTC  CROP  P27 P27_c02.jpg scan_box=7,1500,698,2194 size=697x700 on=page.jpg
2026-12-02 19:37:19 UTC  CROP  P18 P18_c02.jpg scan_box=861,1724,1238,1889 size=700x306 on=G04
2026-12-02 19:38:22 UTC  READINGS  places=19 letters=37 seen_sha256=f58a7749bfa3259c2aa73c9dabfb0f96674e43dc37093ccf7e053b0bc2dc6266
2026-12-02 19:39:38 UTC  CROP  P25 P25_c02.jpg scan_box=39,1288,227,1420 size=700x491 on=page.jpg
2026-12-02 19:41:28 UTC  APPLY  places=19 changed=4 page_sha256=a9ed48372a9b3576a64872ebbf84da0176004def0988411fee8258e2ae22d900 answers_sha256=c6815fb0c5ed9d3f12534d39f434b83ab838503abbcc41b9676ba95596f07ba0 unknown_commands=0
2026-12-02 19:41:28 UTC  DONE  all conditions hold
```
