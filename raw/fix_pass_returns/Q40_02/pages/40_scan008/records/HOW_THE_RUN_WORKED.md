# How the run worked: Q40_02_40_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_02_40_008

Page: cote 40, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 12:22:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 12 |
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 16 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 8 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:44:00 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=21
2026-12-02 11:45:27 UTC  CROP  P02 P02_c01.jpg scan_box=1386,355,1719,418 size=700x132
2026-12-02 11:45:27 UTC  CROP  P03 P03_c01.jpg scan_box=1160,436,1271,478 size=700x265
2026-12-02 11:45:28 UTC  CROP  P05 P05_c01.jpg scan_box=907,688,1034,753 size=700x358
2026-12-02 11:45:28 UTC  CROP  P06 P06_c01.jpg scan_box=1639,631,1706,707 size=617x700
2026-12-02 11:45:28 UTC  CROP  P07 P07_c01.jpg scan_box=605,784,676,852 size=700x670
2026-12-02 11:45:29 UTC  CROP  P08 P08_c01.jpg scan_box=909,736,1056,804 size=700x324
2026-12-02 11:45:29 UTC  CROP  P09 P09_c01.jpg scan_box=1003,848,1216,915 size=700x220
2026-12-02 11:45:29 UTC  CROP  P10 P10_c01.jpg scan_box=1201,833,1261,897 size=656x700
2026-12-02 11:45:29 UTC  CROP  P12 P12_c01.jpg scan_box=1416,895,1512,970 size=700x547
2026-12-02 11:45:29 UTC  CROP  P13 P13_c01.jpg scan_box=1672,1095,1748,1153 size=700x534
2026-12-02 11:45:30 UTC  CROP  P15 P15_c01.jpg scan_box=1134,1394,1218,1454 size=700x500
2026-12-02 11:45:30 UTC  CROP  P16 P16_c01.jpg scan_box=1581,1552,1687,1607 size=700x363
2026-12-02 11:45:30 UTC  CROP  P17 P17_c01.jpg scan_box=1278,1647,1684,1721 size=700x128
2026-12-02 11:45:30 UTC  CROP  P19 P19_c01.jpg scan_box=896,1779,990,1853 size=700x551
2026-12-02 11:45:31 UTC  CROP  P20 P20_c01.jpg scan_box=1383,1751,1527,1831 size=700x389
2026-12-02 11:45:31 UTC  CROP  P20 P20_c02.jpg scan_box=1530,1751,1667,1824 size=700x373
2026-12-02 11:45:31 UTC  CROP  P22 P22_c01.jpg scan_box=175,55,446,307 size=700x651 on=page.jpg
2026-12-02 11:45:31 UTC  CROP  P23 P23_c01.jpg scan_box=247,1672,331,1915 size=242x700 on=page.jpg
2026-12-02 11:46:30 UTC  READINGS  places=19 letters=37 seen_sha256=7de8db15816707fb882de7f0af4a3179decf553183da4e6b44764fcebc6308f4
2026-12-02 11:47:55 UTC  CROP  X01 X01_c01.jpg scan_box=324,1704,636,1808 size=700x233 on=G04
2026-12-02 11:47:56 UTC  CROP  X02 X02_c01.jpg scan_box=365,1802,614,1907 size=700x295 on=G04
2026-12-02 11:47:56 UTC  CROP  X03 X03_c01.jpg scan_box=1189,1751,1385,1869 size=700x421 on=G04
2026-12-02 11:49:25 UTC  APPLY  places=19 changed=11 page_sha256=a5095d7ac6714c98f36032b0459384e5706e7b3773b3dea31ea4855711522f94 answers_sha256=4160abe932058cf913e17ac4fb3b9b172a8cd2dd8635238628b76119e48f233c unknown_commands=0
2026-12-02 11:49:25 UTC  DONE  all conditions hold
2026-12-02 12:22:28 UTC  DONE  all conditions hold
```
