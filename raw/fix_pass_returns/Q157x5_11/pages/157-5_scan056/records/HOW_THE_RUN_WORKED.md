# How the run worked: Q157x5_11_157-5_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_11_157-5_056

Page: cote 157-5, scan 56. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:22 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=9
2026-12-03 15:45:12 UTC  CROP  P01 P01_c01.jpg scan_box=760,161,1001,337 size=700x511
2026-12-03 15:45:12 UTC  CROP  P02 P02_c01.jpg scan_box=614,361,1021,460 size=700x170
2026-12-03 15:45:13 UTC  CROP  P03 P03_c01.jpg scan_box=1167,214,1668,373 size=700x222
2026-12-03 15:45:13 UTC  CROP  P04 P04_c01.jpg scan_box=635,1025,1030,1139 size=700x202
2026-12-03 15:45:13 UTC  CROP  P05 P05_c01.jpg scan_box=704,1172,818,1262 size=700x553
2026-12-03 15:45:13 UTC  CROP  P06 P06_c01.jpg scan_box=895,1277,1053,1402 size=700x554
2026-12-03 15:45:14 UTC  CROP  P06 P06_c02.jpg scan_box=768,1787,1118,1937 size=700x300
2026-12-03 15:45:14 UTC  CROP  P06 P06_c03.jpg scan_box=437,1638,853,1758 size=700x202
2026-12-03 15:45:14 UTC  CROP  P07 P07_c01.jpg scan_box=800,1920,1057,2014 size=700x256
2026-12-03 15:46:26 UTC  CROP  P03 P03_c02.jpg scan_box=1365,252,1663,322 size=700x164
2026-12-03 15:46:26 UTC  CROP  P01 P01_c02.jpg scan_box=773,256,851,330 size=700x664
2026-12-03 15:46:27 UTC  CROP  P06 P06_c04.jpg scan_box=451,1821,903,1965 size=700x223
2026-12-03 15:47:48 UTC  READINGS  places=7 letters=7 seen_sha256=801b7a6be2e50fb29829db060eae571f63bf9227429b95c611c0a8e8a866f996
2026-12-03 15:50:00 UTC  APPLY  places=7 changed=7 page_sha256=2c08f70f35b8de4b3417a0dfc97f2c0650e62e21edab28b31ba7ec71aaa89a77 answers_sha256=686c8e9b3de0da96cf4dc78839067b3d7884f1bb8634df5b2e2b7eea8a839898 unknown_commands=0
2026-12-03 15:50:00 UTC  DONE  all conditions hold
```
