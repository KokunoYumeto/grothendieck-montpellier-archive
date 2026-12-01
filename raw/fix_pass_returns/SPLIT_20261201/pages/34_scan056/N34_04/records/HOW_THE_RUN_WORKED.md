# How the run worked: N34_04_34_056

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_04_34_056

Page: cote 34, scan 56. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:44:18 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=8
2026-12-01 17:44:50 UTC  CROP  P01 P01_c01.jpg scan_box=225,80,341,134 size=700x326
2026-12-01 17:44:51 UTC  CROP  P03 P03_c01.jpg scan_box=747,147,914,212 size=700x272
2026-12-01 17:44:51 UTC  CROP  P06 P06_c01.jpg scan_box=30,273,365,457 size=700x384
2026-12-01 17:44:52 UTC  CROP  P06 P06_c02.jpg scan_box=195,375,441,510 size=700x384
2026-12-01 17:44:52 UTC  CROP  P06 P06_c03.jpg scan_box=200,499,438,566 size=700x197
2026-12-01 17:44:53 UTC  CROP  P18 P18_c01.jpg scan_box=280,1487,560,1581 size=700x235
2026-12-01 17:44:53 UTC  CROP  P22 P22_c01.jpg scan_box=1132,1531,1346,1604 size=700x239
2026-12-01 17:45:25 UTC  READINGS  places=5 letters=9 seen_sha256=91ca01f765ac7e7d8ec2acb75c2df209ea2c1f07ae96e1dd01d7f60840e61a0d
2026-12-01 17:46:02 UTC  CROP  P22 P22_c02.jpg scan_box=1145,1551,1377,1616 size=700x196
2026-12-01 17:46:37 UTC  APPLY  places=5 changed=4 page_sha256=26b32b6f9a9b1a2e564cd54f264740b918f307e7dcdbef5c5a8a080d06ad8276 answers_sha256=3dba00d88e594162c49b5f725878aa3ad3cfa1bd21c87e95a6a66e7024c2e2dd unknown_commands=0
2026-12-01 17:46:37 UTC  DONE  all conditions hold
2026-12-01 18:05:40 UTC  DONE  all conditions hold
```
