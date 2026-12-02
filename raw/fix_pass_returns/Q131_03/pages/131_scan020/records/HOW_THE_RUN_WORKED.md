# How the run worked: Q131_03_131_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_03_131_020

Page: cote 131, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 12:05:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 7 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 17 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:21:47 UTC  PLACES  places=17 pictures=3 his=0 placed_by_map=20
2026-12-02 11:22:41 UTC  CROP  P01 P01_c01.jpg scan_box=435,102,628,196 size=700x341
2026-12-02 11:22:41 UTC  CROP  P02 P02_c01.jpg scan_box=1042,90,1208,184 size=700x396
2026-12-02 11:22:42 UTC  CROP  P03 P03_c01.jpg scan_box=1270,191,1425,266 size=700x339
2026-12-02 11:22:42 UTC  CROP  P03 P03_c02.jpg scan_box=1384,197,1503,273 size=700x447
2026-12-02 11:22:42 UTC  CROP  P04 P04_c01.jpg scan_box=249,298,421,378 size=700x326
2026-12-02 11:22:42 UTC  CROP  P06 P06_c01.jpg scan_box=796,467,1204,560 size=700x160
2026-12-02 11:22:42 UTC  CROP  P08 P08_c01.jpg scan_box=1448,401,1660,548 size=700x485
2026-12-02 11:22:42 UTC  CROP  P09 P09_c01.jpg scan_box=1375,583,1607,663 size=700x241
2026-12-02 11:22:43 UTC  CROP  P10 P10_c01.jpg scan_box=1202,676,1389,747 size=700x266
2026-12-02 11:22:43 UTC  CROP  P14 P14_c01.jpg scan_box=799,974,1054,1063 size=700x244
2026-12-02 11:22:43 UTC  CROP  P15 P15_c01.jpg scan_box=278,1108,619,1195 size=700x179
2026-12-02 11:22:43 UTC  CROP  P16 P16_c01.jpg scan_box=1464,1086,1536,1157 size=700x690
2026-12-02 11:22:43 UTC  CROP  P17 P17_c01.jpg scan_box=658,1212,880,1308 size=700x303
2026-12-02 11:22:43 UTC  CROP  P18 P18_c01.jpg scan_box=960,1205,1072,1267 size=700x388
2026-12-02 11:22:44 UTC  CROP  P19 P19_c01.jpg scan_box=749,1297,1052,1388 size=700x210
2026-12-02 11:22:44 UTC  CROP  P20 P20_c01.jpg scan_box=1292,1282,1654,1370 size=700x170
2026-12-02 11:24:20 UTC  READINGS  places=17 letters=34 seen_sha256=d3805e1d9091ae8f9202f50a2ab1c5a4abdbaf021c1fe749a7f4cf819a31b493
2026-12-02 11:26:00 UTC  CROP  P05 P05_c01.jpg scan_box=299,499,403,582 size=700x559 on=G01
2026-12-02 11:26:01 UTC  CROP  P19 P19_c02.jpg scan_box=1073,1290,1243,1375 size=700x350
2026-12-02 11:28:03 UTC  APPLY  places=17 changed=7 page_sha256=4d35871ad78860c3c6bc295f5396f6101e4c9bf321ec9b07c81fea05a163af31 answers_sha256=074bfff966ee628ac559f6889c8f3950caa3d35106b4283014c3f9b5097c5746 unknown_commands=0
2026-12-02 11:28:03 UTC  DONE  all conditions hold
2026-12-02 12:03:14 UTC  APPLY  places=17 changed=7 page_sha256=4d35871ad78860c3c6bc295f5396f6101e4c9bf321ec9b07c81fea05a163af31 answers_sha256=b8582df09510c9a9da29498a4fd5c32fac6066e7015e5f2f7f282ce9b78b580b unknown_commands=0
2026-12-02 12:03:14 UTC  DONE  all conditions hold
2026-12-02 12:05:10 UTC  DONE  all conditions hold
```
