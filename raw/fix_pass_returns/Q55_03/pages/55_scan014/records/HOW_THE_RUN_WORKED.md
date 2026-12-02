# How the run worked: Q55_03_55_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q55_03_55_014

Page: cote 55, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:04:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:36:10 UTC  PLACES  places=15 pictures=4 his=0 placed_by_map=22
2026-12-02 11:37:19 UTC  CROP  P01 P01_c01.jpg scan_box=249,83,608,175 size=700x179
2026-12-02 11:37:19 UTC  CROP  P02 P02_c01.jpg scan_box=994,92,1262,181 size=700x232
2026-12-02 11:37:19 UTC  CROP  P03 P03_c01.jpg scan_box=1502,209,1602,283 size=700x518
2026-12-02 11:37:20 UTC  CROP  P05 P05_c01.jpg scan_box=801,429,1083,495 size=700x164
2026-12-02 11:37:20 UTC  CROP  P06 P06_c01.jpg scan_box=1478,420,1559,481 size=700x527
2026-12-02 11:37:20 UTC  CROP  P12 P12_c01.jpg scan_box=1017,931,1250,990 size=700x177
2026-12-02 11:37:20 UTC  CROP  P13 P13_c01.jpg scan_box=473,1137,811,1208 size=700x147
2026-12-02 11:37:20 UTC  CROP  P14 P14_c01.jpg scan_box=1395,1122,1483,1184 size=700x493
2026-12-02 11:37:20 UTC  CROP  P15 P15_c01.jpg scan_box=464,1203,688,1304 size=700x316
2026-12-02 11:37:21 UTC  CROP  P16 P16_c01.jpg scan_box=623,1253,694,1316 size=700x621
2026-12-02 11:37:21 UTC  CROP  P19 P19_c01.jpg scan_box=339,1900,831,1992 size=700x131
2026-12-02 11:37:21 UTC  CROP  P20 P20_c01.jpg scan_box=950,1870,1239,1972 size=700x247
2026-12-02 11:37:21 UTC  CROP  P21 P21_c01.jpg scan_box=1378,1913,1501,1971 size=700x330
2026-12-02 11:37:21 UTC  CROP  P22 P22_c01.jpg scan_box=369,2003,1020,2086 size=700x89
2026-12-02 11:37:22 UTC  CROP  P24 P24_c01.jpg scan_box=86,1917,341,2137 size=700x604 on=page.jpg
2026-12-02 11:38:22 UTC  READINGS  places=15 letters=29 seen_sha256=f4e541053a24361e851642c1e2ba646c7c66a8e01e4f9b6a43ef9971104cde03
2026-12-02 11:41:33 UTC  APPLY  places=15 changed=5 page_sha256=57eaa7e27531edaf9341d1281bfe3e56efb8763a82ec0804609c31dcca501926 answers_sha256=8b7a918bd08588f207e4233bdd509df026dfeea6e5796e2241774cc0828a8f16 unknown_commands=0
2026-12-02 11:41:33 UTC  DONE  all conditions hold
2026-12-02 12:03:46 UTC  DONE  all conditions hold
2026-12-02 12:04:11 UTC  DONE  all conditions hold
```
