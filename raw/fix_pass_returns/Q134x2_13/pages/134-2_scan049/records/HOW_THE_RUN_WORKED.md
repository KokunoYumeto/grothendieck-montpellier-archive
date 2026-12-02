# How the run worked: Q134x2_13_134-2_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_13_134-2_049

Page: cote 134-2, scan 49. Written by tools/done.py from out/progress.log, 2026-12-02 08:53:27 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 1 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 16 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SKELETON | 5 |
| STROKE | 13 |

| confidence | places |
|---|---|
| high | 18 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 8 |
| kept, without a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:36:50 UTC  PLACES  places=20 pictures=6 his=1 placed_by_map=22
2026-12-02 08:37:32 UTC  CROP  P02 P02_c01.jpg scan_box=1384,373,1581,426 size=700x188
2026-12-02 08:37:33 UTC  CROP  P04 P04_c01.jpg scan_box=573,775,648,829 size=700x504
2026-12-02 08:37:33 UTC  CROP  P06 P06_c01.jpg scan_box=390,842,471,893 size=700x441
2026-12-02 08:37:33 UTC  CROP  P12 P12_c01.jpg scan_box=481,1177,571,1227 size=700x389
2026-12-02 08:37:33 UTC  CROP  P16 P16_c01.jpg scan_box=742,1311,799,1368 size=700x700
2026-12-02 08:37:33 UTC  CROP  P17 P17_c01.jpg scan_box=322,1425,586,1496 size=700x188
2026-12-02 08:37:33 UTC  CROP  P18 P18_c01.jpg scan_box=1444,1441,1568,1509 size=700x384
2026-12-02 08:37:34 UTC  CROP  P19 P19_c01.jpg scan_box=536,1652,635,1708 size=700x396
2026-12-02 08:37:34 UTC  CROP  P20 P20_c01.jpg scan_box=649,1637,729,1705 size=700x595
2026-12-02 08:37:34 UTC  CROP  P21 P21_c01.jpg scan_box=796,1781,878,1839 size=700x495
2026-12-02 08:37:34 UTC  CROP  P22 P22_c01.jpg scan_box=875,1773,938,1840 size=658x700
2026-12-02 08:37:35 UTC  CROP  P23 P23_c01.jpg scan_box=167,291,315,367 size=700x359 on=page.jpg
2026-12-02 08:38:19 UTC  READINGS  places=20 letters=37 seen_sha256=3f00e8dc94876bb594315868d1f2a73876ae5402ba0c8166371b2fe4193d9f51
2026-12-02 08:39:54 UTC  CROP  P09 P09_c01.jpg scan_box=1344,1040,1546,1102 size=700x215
2026-12-02 08:39:54 UTC  CROP  P01 P01_c01.jpg scan_box=973,77,1317,160 size=700x169
2026-12-02 08:39:54 UTC  CROP  X01 X01_c01.jpg scan_box=1041,840,1257,893 size=700x172 on=G03
2026-12-02 08:41:08 UTC  APPLY  places=20 changed=4 page_sha256=41c070adbd4cd9b42d99fffe88910490a7df17ddf5484f655eec6019dfbb6ef7 answers_sha256=6f944e848c61e4b631ce157cd58f60bf0e5c0bad68819ecad36e1d35f0f11f1e unknown_commands=0
2026-12-02 08:41:08 UTC  DONE  all conditions hold
2026-12-02 08:53:27 UTC  DONE  all conditions hold
```
