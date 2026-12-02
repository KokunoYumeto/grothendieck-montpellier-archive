# How the run worked: Q1_48_1_070

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q1_48_1_070

Page: cote 1, scan 70. Written by tools/done.py from out/progress.log, 2026-12-02 08:55:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 5 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 5 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| HIS | 2 |
| INK | 6 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 10 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 12 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:45:36 UTC  PLACES  places=15 pictures=5 his=5 placed_by_map=15
2026-12-02 08:46:27 UTC  CROP  P01 P01_c01.jpg scan_box=203,39,715,109 size=700x96
2026-12-02 08:46:27 UTC  CROP  P02 P02_c01.jpg scan_box=594,95,877,168 size=700x181
2026-12-02 08:46:28 UTC  CROP  P03 P03_c01.jpg scan_box=1404,103,1627,172 size=700x217
2026-12-02 08:46:28 UTC  CROP  P04 P04_c01.jpg scan_box=986,212,1240,291 size=700x218
2026-12-02 08:46:28 UTC  CROP  P05 P05_c01.jpg scan_box=626,299,1008,365 size=700x121
2026-12-02 08:46:28 UTC  CROP  P05 P05_c02.jpg scan_box=1060,301,1585,383 size=700x109
2026-12-02 08:46:28 UTC  CROP  P06 P06_c01.jpg scan_box=988,531,1547,601 size=700x88
2026-12-02 08:46:28 UTC  CROP  P07 P07_c01.jpg scan_box=843,867,1249,965 size=700x169
2026-12-02 08:46:29 UTC  CROP  P08 P08_c01.jpg scan_box=906,1043,1149,1123 size=700x230
2026-12-02 08:46:29 UTC  CROP  P09 P09_c01.jpg scan_box=696,1122,890,1211 size=700x321
2026-12-02 08:46:29 UTC  CROP  P10 P10_c01.jpg scan_box=1096,1130,1364,1216 size=700x225
2026-12-02 08:46:29 UTC  CROP  P11 P11_c01.jpg scan_box=1426,1143,1610,1217 size=700x282
2026-12-02 08:46:29 UTC  CROP  P12 P12_c01.jpg scan_box=850,1211,1163,1291 size=700x179
2026-12-02 08:46:30 UTC  CROP  P13 P13_c01.jpg scan_box=1182,1300,1562,1367 size=700x123
2026-12-02 08:46:30 UTC  CROP  P14 P14_c01.jpg scan_box=976,1478,1152,1558 size=700x318
2026-12-02 08:46:30 UTC  CROP  P15 P15_c01.jpg scan_box=1278,1475,1420,1557 size=700x404
2026-12-02 08:47:55 UTC  READINGS  places=15 letters=30 seen_sha256=890e1f7b2bb434a53ab75b612ef8ffc809f6d682c483df2d46ea0a12c4e245ef
2026-12-02 08:49:05 UTC  CROP  X01 X01_c01.jpg scan_box=1277,1355,1500,1434 size=700x248 on=G04
2026-12-02 08:49:06 UTC  CROP  X02 X02_c01.jpg scan_box=377,1332,1085,1489 size=700x155 on=page.jpg
2026-12-02 08:49:06 UTC  CROP  P05 P05_c03.jpg scan_box=643,297,769,363 size=700x367
2026-12-02 08:49:06 UTC  CROP  P07 P07_c02.jpg scan_box=769,877,1191,959 size=700x136
2026-12-02 08:49:38 UTC  CROP  X01 X01_c02.jpg scan_box=1148,1346,1393,1426 size=700x229 on=G04
2026-12-02 08:51:39 UTC  APPLY  places=15 changed=3 page_sha256=e7bfee32218a2744f68cad4484b386369ef7d1a4be8eb8ad18ee9a698a1a932b answers_sha256=d8c47f96cc204535f05c462a27291d9e8a4d79ab8d5d3496f07613d8070ef6dd unknown_commands=0
2026-12-02 08:51:39 UTC  DONE  all conditions hold
2026-12-02 08:53:30 UTC  DONE  all conditions hold
2026-12-02 08:55:36 UTC  DONE  all conditions hold
```
