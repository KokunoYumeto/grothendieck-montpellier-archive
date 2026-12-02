# How the run worked: Q14_10_14_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_10_14_028

Page: cote 14, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 10:15:23 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 13 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:37:12 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=24
2026-12-02 09:38:25 UTC  CROP  P01 P01_c01.jpg scan_box=951,69,1300,159 size=700x181
2026-12-02 09:38:25 UTC  CROP  P02 P02_c01.jpg scan_box=1267,155,1521,255 size=700x276
2026-12-02 09:38:26 UTC  CROP  P03 P03_c01.jpg scan_box=1070,262,1329,363 size=700x273
2026-12-02 09:38:26 UTC  CROP  P04 P04_c01.jpg scan_box=617,386,1103,478 size=700x133
2026-12-02 09:38:26 UTC  CROP  P06 P06_c01.jpg scan_box=725,613,832,701 size=700x576
2026-12-02 09:38:26 UTC  CROP  P07 P07_c01.jpg scan_box=893,599,1150,721 size=700x332
2026-12-02 09:38:26 UTC  CROP  P09 P09_c01.jpg scan_box=1277,709,1467,819 size=700x405
2026-12-02 09:38:26 UTC  CROP  P10 P10_c01.jpg scan_box=1163,987,1513,1071 size=700x168
2026-12-02 09:38:27 UTC  CROP  P11 P11_c01.jpg scan_box=1202,1105,1419,1186 size=700x261
2026-12-02 09:38:27 UTC  CROP  P12 P12_c01.jpg scan_box=392,1425,628,1516 size=700x270
2026-12-02 09:38:27 UTC  CROP  P13 P13_c01.jpg scan_box=570,1503,812,1583 size=700x231
2026-12-02 09:38:27 UTC  CROP  P14 P14_c01.jpg scan_box=225,1595,493,1705 size=700x287
2026-12-02 09:38:27 UTC  CROP  P15 P15_c01.jpg scan_box=503,1594,734,1690 size=700x291
2026-12-02 09:38:27 UTC  CROP  P16 P16_c01.jpg scan_box=677,1603,781,1682 size=700x532
2026-12-02 09:38:28 UTC  CROP  P18 P18_c01.jpg scan_box=772,1713,906,1798 size=700x444
2026-12-02 09:38:28 UTC  CROP  P19 P19_c01.jpg scan_box=1189,1697,1597,1789 size=700x158
2026-12-02 09:38:28 UTC  CROP  P21 P21_c01.jpg scan_box=1458,1988,1693,2060 size=700x214
2026-12-02 09:38:28 UTC  CROP  P23 P23_c01.jpg scan_box=761,2059,907,2124 size=700x312
2026-12-02 09:38:28 UTC  CROP  P24 P24_c01.jpg scan_box=1286,2059,1429,2125 size=700x323
2026-12-02 09:40:15 UTC  READINGS  places=18 letters=34 seen_sha256=7e79c0015f7cf443d57aff26fac73cc051cff4b2ea7f0d68c112412ae0526a7f
2026-12-02 09:43:09 UTC  APPLY  places=18 changed=11 page_sha256=1f3960c4f7dbe212d747df427b635a7179af65f35a990fda70cd95e70ea88c6b answers_sha256=d44f5941047038d8b0565e23f0b57e9508060329a46f7cb4905b754a66230424 unknown_commands=0
2026-12-02 09:43:09 UTC  DONE  all conditions hold
2026-12-02 10:15:23 UTC  DONE  all conditions hold
```
