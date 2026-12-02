# How the run worked: Q156x3s_02_156-3_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x3s_02_156-3_016

Page: cote 156-3, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:58 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:45:42 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=9
2026-12-02 15:46:24 UTC  CROP  P01 P01_c01.jpg scan_box=1180,88,1421,182 size=700x273
2026-12-02 15:46:24 UTC  CROP  P02 P02_c01.jpg scan_box=161,202,564,542 size=700x591
2026-12-02 15:46:24 UTC  CROP  P02 P02_c02.jpg scan_box=1400,201,1642,504 size=559x700
2026-12-02 15:46:24 UTC  CROP  P03 P03_c01.jpg scan_box=329,672,911,963 size=700x350
2026-12-02 15:46:25 UTC  CROP  P03 P03_c02.jpg scan_box=874,806,1340,1058 size=700x379
2026-12-02 15:46:25 UTC  CROP  P04 P04_c01.jpg scan_box=1426,1188,1656,1271 size=700x253
2026-12-02 15:46:25 UTC  CROP  P05 P05_c01.jpg scan_box=255,1383,424,1475 size=700x381
2026-12-02 15:46:25 UTC  CROP  P06 P06_c01.jpg scan_box=468,1387,540,1446 size=700x574
2026-12-02 15:46:25 UTC  CROP  P07 P07_c01.jpg scan_box=542,1344,810,1457 size=700x295
2026-12-02 15:46:25 UTC  CROP  P08 P08_c01.jpg scan_box=1148,1310,1391,1393 size=700x239
2026-12-02 15:46:26 UTC  CROP  P09 P09_c01.jpg scan_box=254,1532,552,1634 size=700x240
2026-12-02 15:47:29 UTC  READINGS  places=9 letters=14 seen_sha256=04f0f56750ed199341c27005644f3bff753c445779c097b58e9cd8cf360e3553
2026-12-02 15:48:06 UTC  CROP  P03 P03_c03.jpg scan_box=337,962,522,1083 size=700x458
2026-12-02 15:48:06 UTC  CROP  P08 P08_c02.jpg scan_box=1072,206,1296,301 size=700x297 on=G01
2026-12-02 15:48:58 UTC  APPLY  places=9 changed=7 page_sha256=d07a7f84733ece99fcfc12c613c032d3cc3241b832dbaac6a59c2c8402afd2f6 answers_sha256=8641cf7f58f115c3945fd8b18bc8201be06fc2ad54053dc652213195a675e653 unknown_commands=0
2026-12-02 15:48:58 UTC  DONE  all conditions hold
```
