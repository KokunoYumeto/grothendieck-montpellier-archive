# How the run worked: Q156x4s_06_156-4_054

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_06_156-4_054

Page: cote 156-4, scan 54. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:49 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=22
2026-12-02 15:58:26 UTC  CROP  P01 P01_c01.jpg scan_box=261,271,385,362 size=700x514
2026-12-02 15:58:26 UTC  CROP  P02 P02_c01.jpg scan_box=634,259,814,351 size=700x358
2026-12-02 15:58:26 UTC  CROP  P03 P03_c01.jpg scan_box=943,247,1108,352 size=700x445
2026-12-02 15:58:27 UTC  CROP  P04 P04_c01.jpg scan_box=925,361,1091,427 size=700x278
2026-12-02 15:58:27 UTC  CROP  P05 P05_c01.jpg scan_box=1339,354,1519,457 size=700x401
2026-12-02 15:58:27 UTC  CROP  P06 P06_c01.jpg scan_box=1303,596,1487,672 size=700x289
2026-12-02 15:58:27 UTC  CROP  P07 P07_c01.jpg scan_box=996,790,1090,866 size=700x566
2026-12-02 15:58:27 UTC  CROP  P08 P08_c01.jpg scan_box=855,945,1025,1042 size=700x399
2026-12-02 15:58:28 UTC  CROP  P09 P09_c01.jpg scan_box=525,1061,683,1132 size=700x315
2026-12-02 15:58:28 UTC  CROP  P11 P11_c01.jpg scan_box=629,1376,937,1485 size=700x248
2026-12-02 15:58:28 UTC  CROP  P12 P12_c01.jpg scan_box=1383,1412,1569,1502 size=700x339
2026-12-02 15:58:28 UTC  CROP  P13 P13_c01.jpg scan_box=598,1543,918,1639 size=700x210
2026-12-02 15:58:28 UTC  CROP  P14 P14_c01.jpg scan_box=925,1560,1046,1627 size=700x388
2026-12-02 15:58:29 UTC  CROP  P17 P17_c01.jpg scan_box=1306,1812,1411,1873 size=700x407
2026-12-02 15:58:29 UTC  CROP  P21 P21_c01.jpg scan_box=1480,2187,1651,2273 size=700x352
2026-12-02 15:58:29 UTC  CROP  P22 P22_c01.jpg scan_box=843,2224,1552,2315 size=700x90
2026-12-02 15:59:40 UTC  READINGS  places=16 letters=21 seen_sha256=3c130c08baed781e766c31da7b96b7fb9ce534a85806dcbd273b154154a2c76d
2026-12-02 16:00:17 UTC  CROP  P22 P22_c02.jpg scan_box=1076,2225,1394,2292 size=700x147
2026-12-02 16:00:17 UTC  CROP  X01 X01_c01.jpg scan_box=1439,1699,1598,1798 size=700x436 on=G04
2026-12-02 16:03:37 UTC  APPLY  places=16 changed=8 page_sha256=2db6e3d8659ee4f3bb68332793af7719fcde77e658beb439f2033adcdde27224 answers_sha256=39f2ad2ce136b719a32e8bcb1be8677c9487c9030d1ef9dd474965a4e5df85de unknown_commands=0
2026-12-02 16:03:38 UTC  DONE  all conditions hold
```
