# How the run worked: Q93_09_93_186

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_09_93_186

Page: cote 93, scan 186. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:42:05 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=12
2026-12-02 11:43:23 UTC  CROP  P01 P01_c01.jpg scan_box=302,22,468,108 size=700x363
2026-12-02 11:43:24 UTC  CROP  P03 P03_c01.jpg scan_box=1155,117,1446,185 size=700x164
2026-12-02 11:43:24 UTC  CROP  P04 P04_c01.jpg scan_box=405,345,730,453 size=700x233
2026-12-02 11:43:25 UTC  CROP  P04 P04_c02.jpg scan_box=837,341,1081,458 size=700x336
2026-12-02 11:43:25 UTC  CROP  P05 P05_c01.jpg scan_box=273,915,595,1030 size=700x250 on=G03
2026-12-02 11:43:26 UTC  CROP  P08 P08_c01.jpg scan_box=862,1054,1253,1161 size=700x192 on=G03
2026-12-02 11:43:26 UTC  CROP  P09 P09_c01.jpg scan_box=1244,1173,1656,1278 size=700x178
2026-12-02 11:43:27 UTC  CROP  P11 P11_c01.jpg scan_box=1468,1296,1652,1375 size=700x301
2026-12-02 11:43:27 UTC  CROP  P12 P12_c01.jpg scan_box=678,1368,1197,1451 size=700x112
2026-12-02 11:43:28 UTC  CROP  P13 P13_c01.jpg scan_box=54,559,414,652 size=700x181 on=G01
2026-12-02 11:43:29 UTC  CROP  P19 P19_c01.jpg scan_box=62,1333,561,1491 size=700x222 on=G03
2026-12-02 11:44:35 UTC  CROP  P04 P04_c03.jpg scan_box=476,195,799,362 size=700x362
2026-12-02 11:44:36 UTC  CROP  P08 P08_c02.jpg scan_box=1342,1049,1605,1162 size=700x301 on=G03
2026-12-02 11:44:36 UTC  CROP  X01 X01_c01.jpg scan_box=1246,428,1618,577 size=700x280 on=G01
2026-12-02 11:45:47 UTC  READINGS  places=10 letters=19 seen_sha256=49b076876198155a6b2d476a0636f7a269ad4e05e4ed45ded1fac4d170697429
2026-12-02 11:46:52 UTC  CROP  P13 P13_c02.jpg scan_box=313,567,412,631 size=700x453 on=G01
2026-12-02 11:46:53 UTC  CROP  P04 P04_c04.jpg scan_box=647,431,705,524 size=437x700
2026-12-02 11:48:21 UTC  APPLY  places=10 changed=6 page_sha256=fcaa5c828cd2f4e9573aa7a234c3b2792ed5cb2bb52cebeae190ada23b89e06b answers_sha256=941fb39c78016fe496ae6851a21b9dbcf5ff223b9a508a8132a24de74bb6c5df unknown_commands=0
2026-12-02 11:48:22 UTC  DONE  all conditions hold
2026-12-02 12:13:03 UTC  DONE  all conditions hold
```
