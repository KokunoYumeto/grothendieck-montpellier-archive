# How the run worked: Q101_01_101_003

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q101_01_101_003

Page: cote 101, scan 3. Written by tools/done.py from out/progress.log, 2026-12-02 12:55:13 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 9 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:14:14 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=22
2026-12-02 12:16:20 UTC  CROP  P02 P02_c01.jpg scan_box=730,356,1068,434 size=700x162
2026-12-02 12:16:20 UTC  CROP  P04 P04_c01.jpg scan_box=1089,633,1244,723 size=700x406
2026-12-02 12:16:20 UTC  CROP  P05 P05_c01.jpg scan_box=1039,746,1464,890 size=700x237
2026-12-02 12:16:20 UTC  CROP  P05 P05_c02.jpg scan_box=249,752,564,861 size=700x242
2026-12-02 12:16:21 UTC  CROP  P09 P09_c01.jpg scan_box=1363,1028,1517,1106 size=700x355
2026-12-02 12:16:21 UTC  CROP  P11 P11_c01.jpg scan_box=735,1179,808,1244 size=700x623
2026-12-02 12:16:21 UTC  CROP  P16 P16_c01.jpg scan_box=1131,1246,1430,1340 size=700x220
2026-12-02 12:16:21 UTC  CROP  P17 P17_c01.jpg scan_box=1545,1268,1622,1348 size=674x700
2026-12-02 12:16:22 UTC  CROP  P20 P20_c01.jpg scan_box=248,1387,563,1453 size=700x147
2026-12-02 12:16:22 UTC  CROP  P21 P21_c01.jpg scan_box=311,1458,666,1624 size=700x327
2026-12-02 12:16:22 UTC  CROP  P21 P21_c02.jpg scan_box=788,1459,1439,1704 size=700x263
2026-12-02 12:16:22 UTC  CROP  P21 P21_c03.jpg scan_box=957,1685,1438,1905 size=700x320
2026-12-02 12:16:23 UTC  CROP  P22 P22_c01.jpg scan_box=493,1915,713,2064 size=700x474
2026-12-02 12:16:23 UTC  CROP  P22 P22_c02.jpg scan_box=938,1924,1179,2046 size=700x354
2026-12-02 12:16:23 UTC  CROP  P24 P24_c01.jpg scan_box=1489,1580,1712,1739 size=700x499 on=G04
2026-12-02 12:16:23 UTC  CROP  P25 P25_c01.jpg scan_box=1484,1775,1716,2020 size=663x700 on=G05
2026-12-02 12:17:30 UTC  READINGS  places=14 letters=28 seen_sha256=94f8787437b1bc7e63b5a631a5fab78082134b9fa8f24720527e22d900c1b32d
2026-12-02 12:18:54 UTC  CROP  P05 P05_c03.jpg scan_box=562,756,768,852 size=700x326
2026-12-02 12:18:54 UTC  CROP  P21 P21_c04.jpg scan_box=1098,1451,1401,1552 size=700x233
2026-12-02 12:25:29 UTC  APPLY  places=14 changed=5 page_sha256=eaf2dad06560e5a21ebe07fd6b14149c3eeb439b1ca9596f0bca59549a5e292a answers_sha256=41867deeb5f3784f52f733a4e0552c11ba5002b2193cfdfe8eab6d07479a906b unknown_commands=0
2026-12-02 12:25:29 UTC  DONE  all conditions hold
2026-12-02 12:55:13 UTC  DONE  all conditions hold
```
