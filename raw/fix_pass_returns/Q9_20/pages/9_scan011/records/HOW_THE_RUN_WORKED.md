# How the run worked: Q9_20_9_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q9_20_9_011

Page: cote 9, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 12:25:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:22 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=36
2026-12-02 11:41:39 UTC  CROP  P04 P04_c01.jpg scan_box=785,80,1257,232 size=700x225
2026-12-02 11:41:39 UTC  CROP  P05 P05_c01.jpg scan_box=1195,233,1649,297 size=700x99
2026-12-02 11:41:40 UTC  CROP  P06 P06_c01.jpg scan_box=663,452,778,504 size=700x317
2026-12-02 11:41:40 UTC  CROP  P07 P07_c01.jpg scan_box=541,515,615,572 size=700x539
2026-12-02 11:41:41 UTC  CROP  P08 P08_c01.jpg scan_box=881,507,967,570 size=700x513
2026-12-02 11:41:41 UTC  CROP  P10 P10_c01.jpg scan_box=584,704,758,783 size=700x318
2026-12-02 11:41:41 UTC  CROP  P11 P11_c01.jpg scan_box=1038,776,1273,848 size=700x214
2026-12-02 11:41:42 UTC  CROP  P13 P13_c01.jpg scan_box=217,876,340,927 size=700x290
2026-12-02 11:41:42 UTC  CROP  P18 P18_c01.jpg scan_box=470,941,569,994 size=700x375
2026-12-02 11:41:42 UTC  CROP  P19 P19_c01.jpg scan_box=647,1010,758,1071 size=700x385
2026-12-02 11:41:43 UTC  CROP  P20 P20_c01.jpg scan_box=1296,1013,1492,1063 size=700x179
2026-12-02 11:41:43 UTC  CROP  P23 P23_c01.jpg scan_box=1189,1159,1298,1200 size=700x263
2026-12-02 11:41:43 UTC  CROP  P29 P29_c01.jpg scan_box=1051,1438,1159,1494 size=700x363
2026-12-02 11:41:44 UTC  CROP  P30 P30_c01.jpg scan_box=1255,1439,1315,1493 size=700x630
2026-12-02 11:41:44 UTC  CROP  P33 P33_c01.jpg scan_box=431,1720,617,1786 size=700x248
2026-12-02 11:41:44 UTC  CROP  P33 P33_c02.jpg scan_box=631,1718,920,1785 size=700x162
2026-12-02 11:41:45 UTC  CROP  P37 P37_c01.jpg scan_box=15,2085,84,2139 size=700x548 on=page.jpg
2026-12-02 11:42:34 UTC  READINGS  places=16 letters=32 seen_sha256=322f92db06fb174e0ae44b2622bc95bf98ca50dc33f13d7bc80987b076f388e8
2026-12-02 11:45:09 UTC  APPLY  places=16 changed=4 page_sha256=6a2a7749944fd7b5e1040e1aa630b41124e8da4050a26b843bda6a7cc8a13050 answers_sha256=1a3692d47a0c6b06236d8a5d0145cd8b3309be8833626575558277fb33efb21e unknown_commands=0
2026-12-02 11:45:09 UTC  DONE  all conditions hold
2026-12-02 12:25:22 UTC  DONE  all conditions hold
```
