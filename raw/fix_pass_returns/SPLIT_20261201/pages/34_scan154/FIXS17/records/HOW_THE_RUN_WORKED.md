# How the run worked: FIXS17_34_154

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_154

Page: cote 34, scan 154. Written by tools/done.py from out/progress.log, 2026-12-01 15:18:44 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:17:42 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=8
2026-12-01 15:17:56 UTC  CROP  P03 P03_c01.jpg scan_box=961,156,1217,236 size=700x219
2026-12-01 15:17:56 UTC  CROP  P07 P07_c01.jpg scan_box=1239,449,1375,509 size=700x309
2026-12-01 15:17:56 UTC  CROP  P15 P15_c01.jpg scan_box=1392,1086,1631,1190 size=700x305
2026-12-01 15:17:56 UTC  CROP  P18 P18_c01.jpg scan_box=679,1441,935,1519 size=700x213
2026-12-01 15:17:56 UTC  CROP  P23 P23_c01.jpg scan_box=338,1686,690,1770 size=700x167
2026-12-01 15:17:56 UTC  CROP  P24 P24_c01.jpg scan_box=775,1673,1011,1754 size=700x240
2026-12-01 15:17:56 UTC  CROP  P25 P25_c01.jpg scan_box=1233,1639,1391,1725 size=700x381
2026-12-01 15:17:56 UTC  CROP  P27 P27_c01.jpg scan_box=1446,1702,1643,1777 size=700x266
2026-12-01 15:18:12 UTC  READINGS  places=8 letters=15 seen_sha256=507fd7cc2f1f974e791b4359de7ad4bf74143246085abf97422e3e505dd355db
2026-12-01 15:18:25 UTC  CROP  P15 P15_c02.jpg scan_box=280,1245,546,1332 size=700x229 on=G03
2026-12-01 15:18:25 UTC  CROP  P23 P23_c02.jpg scan_box=522,1666,798,1751 size=700x216 on=G03
2026-12-01 15:18:25 UTC  CROP  P27 P27_c02.jpg scan_box=782,1733,1059,1827 size=700x238 on=G03
2026-12-01 15:18:43 UTC  APPLY  places=8 changed=2 page_sha256=2ff458d543b01a661219944e3c471f1dadeb37f7ca8b7b7b0a1e3c8f328aadd2 answers_sha256=fa5d8a4de4b103569cb679e40440765c4e9c8e488eb02ce42e9c82ff6d5f7e53 unknown_commands=0
2026-12-01 15:18:44 UTC  DONE  all conditions hold
```
