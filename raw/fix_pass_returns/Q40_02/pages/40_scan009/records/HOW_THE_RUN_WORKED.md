# How the run worked: Q40_02_40_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_02_40_009

Page: cote 40, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:49:26 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=16
2026-12-02 11:50:57 UTC  CROP  P01 P01_c01.jpg scan_box=820,80,1044,154 size=700x231
2026-12-02 11:50:57 UTC  CROP  P02 P02_c01.jpg scan_box=1331,359,1699,442 size=700x158
2026-12-02 11:50:57 UTC  CROP  P04 P04_c01.jpg scan_box=1475,448,1547,498 size=700x486
2026-12-02 11:50:57 UTC  CROP  P06 P06_c01.jpg scan_box=951,1217,1048,1278 size=700x440
2026-12-02 11:50:57 UTC  CROP  P07 P07_c01.jpg scan_box=1504,1278,1608,1360 size=700x552
2026-12-02 11:50:58 UTC  CROP  P08 P08_c01.jpg scan_box=676,1407,775,1469 size=700x438
2026-12-02 11:50:58 UTC  CROP  P09 P09_c01.jpg scan_box=1342,1447,1602,1530 size=700x223
2026-12-02 11:50:58 UTC  CROP  P10 P10_c01.jpg scan_box=1086,1543,1327,1621 size=700x227
2026-12-02 11:50:58 UTC  CROP  P11 P11_c01.jpg scan_box=816,1669,959,1761 size=700x450
2026-12-02 11:50:58 UTC  CROP  P12 P12_c01.jpg scan_box=1004,1688,1235,1757 size=700x209
2026-12-02 11:50:59 UTC  CROP  P15 P15_c01.jpg scan_box=838,1994,947,2064 size=700x450
2026-12-02 11:50:59 UTC  CROP  P16 P16_c01.jpg scan_box=518,2128,716,2202 size=700x262
2026-12-02 11:52:11 UTC  CROP  P16 P16_c02.jpg scan_box=633,2130,752,2197 size=700x394
2026-12-02 11:52:49 UTC  READINGS  places=12 letters=22 seen_sha256=9af5e73692d8917d04242ced87c45a36a742ec050050fc5cef67312769d080c9
2026-12-02 11:53:17 UTC  CROP  P11 P11_c02.jpg scan_box=1559,1532,1710,1611 size=700x366
2026-12-02 11:54:20 UTC  APPLY  places=12 changed=4 page_sha256=501e14fe728ba2939fee8b855e30821a109b0aa3e2d9fa0d78ed8b5518960c3a answers_sha256=41451e10d115634ade8523641648a59c6002b4c0033889d145428c49a29004e3 unknown_commands=0
2026-12-02 11:54:20 UTC  DONE  all conditions hold
2026-12-02 12:22:28 UTC  DONE  all conditions hold
```
