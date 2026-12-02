# How the run worked: Q23_15_23_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_15_23_010

Page: cote 23, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 12:17:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:39:46 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=16
2026-12-02 11:41:05 UTC  CROP  P01 P01_c01.jpg scan_box=1037,122,1413,167 size=700x84
2026-12-02 11:41:05 UTC  CROP  P02 P02_c01.jpg scan_box=856,359,1192,450 size=700x190
2026-12-02 11:41:05 UTC  CROP  P03 P03_c01.jpg scan_box=1372,544,1636,655 size=700x294
2026-12-02 11:41:05 UTC  CROP  P04 P04_c01.jpg scan_box=1387,659,1563,799 size=700x557
2026-12-02 11:41:06 UTC  CROP  P05 P05_c01.jpg scan_box=867,807,1181,899 size=700x205
2026-12-02 11:41:06 UTC  CROP  P06 P06_c01.jpg scan_box=488,978,567,1028 size=700x443
2026-12-02 11:41:06 UTC  CROP  P07 P07_c01.jpg scan_box=496,1028,713,1094 size=700x213
2026-12-02 11:41:06 UTC  CROP  P08 P08_c01.jpg scan_box=1257,1131,1464,1208 size=700x260
2026-12-02 11:41:06 UTC  CROP  P09 P09_c01.jpg scan_box=495,1537,850,1654 size=700x231
2026-12-02 11:41:06 UTC  CROP  P10 P10_c01.jpg scan_box=1510,1669,1631,1769 size=700x579
2026-12-02 11:41:07 UTC  CROP  P11 P11_c01.jpg scan_box=1439,1914,1747,2006 size=700x209
2026-12-02 11:41:07 UTC  CROP  P12 P12_c01.jpg scan_box=813,1989,1242,2075 size=700x140
2026-12-02 11:41:07 UTC  CROP  P12 P12_c02.jpg scan_box=1289,2007,1692,2112 size=700x182
2026-12-02 11:41:07 UTC  CROP  P13 P13_c01.jpg scan_box=1001,2096,1154,2177 size=700x371
2026-12-02 11:41:07 UTC  CROP  P14 P14_c01.jpg scan_box=1278,2098,1423,2178 size=700x386
2026-12-02 11:41:08 UTC  CROP  P15 P15_c01.jpg scan_box=520,2157,823,2218 size=700x141
2026-12-02 11:41:08 UTC  CROP  P17 P17_c01.jpg scan_box=51,866,420,1198 size=700x630 on=page.jpg
2026-12-02 11:42:47 UTC  READINGS  places=16 letters=30 seen_sha256=4b2f6c1425aaaf8dce49dc496cb7600057082abd0b9165b5e8dfdb2bc719cb04
2026-12-02 11:44:55 UTC  CROP  P05 P05_c02.jpg scan_box=1176,810,1323,881 size=700x338
2026-12-02 11:44:55 UTC  CROP  X01 X01_c01.jpg scan_box=634,1117,941,1209 size=700x210 on=G03
2026-12-02 11:47:13 UTC  APPLY  places=16 changed=8 page_sha256=e5a3fa5aca44692942d5b81abfce5cbe9c995901dd0c566bb65a4ea4413ccfb9 answers_sha256=4cb7ff6f39dd72ed1cc1e97feaaa4f03436be8568a45f7e248755fd8780fffdb unknown_commands=0
2026-12-02 11:47:14 UTC  DONE  all conditions hold
2026-12-02 12:17:14 UTC  DONE  all conditions hold
```
