# How the run worked: Q18_02_18_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q18_02_18_051

Page: cote 18, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 13:10:09 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:00:02 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-02 13:01:17 UTC  CROP  P01 P01_c01.jpg scan_box=450,188,512,247 size=700x666
2026-12-02 13:01:17 UTC  CROP  P06 P06_c01.jpg scan_box=294,470,619,573 size=700x222
2026-12-02 13:01:17 UTC  CROP  P08 P08_c01.jpg scan_box=1230,965,1447,1069 size=700x335
2026-12-02 13:01:18 UTC  CROP  P09 P09_c01.jpg scan_box=636,1117,1276,1189 size=700x79
2026-12-02 13:01:18 UTC  CROP  P11 P11_c01.jpg scan_box=307,1511,402,1604 size=700x685
2026-12-02 13:01:18 UTC  CROP  P12 P12_c01.jpg scan_box=1414,1576,1523,1655 size=700x507
2026-12-02 13:01:18 UTC  CROP  P13 P13_c01.jpg scan_box=648,1629,815,1743 size=700x478
2026-12-02 13:01:18 UTC  CROP  P15 P15_c01.jpg scan_box=723,1888,839,1957 size=700x416
2026-12-02 13:01:19 UTC  CROP  P16 P16_c01.jpg scan_box=1384,1933,1456,2013 size=630x700
2026-12-02 13:01:19 UTC  CROP  P17 P17_c01.jpg scan_box=3,714,574,1331 size=648x700 on=page.jpg
2026-12-02 13:01:19 UTC  CROP  P17 P17_c02.jpg scan_box=3,1186,536,1787 size=621x700 on=page.jpg
2026-12-02 13:01:19 UTC  CROP  X01 X01_c01.jpg scan_box=889,356,1018,444 size=700x478 on=G02
2026-12-02 13:02:36 UTC  CROP  X02 X02_c01.jpg scan_box=792,474,894,547 size=700x501 on=G02
2026-12-02 13:03:14 UTC  READINGS  places=10 letters=20 seen_sha256=a598063207271760eec34a236d2a26fbdbeb06dbabc05ddb27a1a1c9e5bf6d6c
2026-12-02 13:04:42 UTC  CROP  X03 X03_c01.jpg scan_box=292,592,496,689 size=700x333 on=G02
2026-12-02 13:05:53 UTC  CROP  X04 X04_c01.jpg scan_box=292,1323,820,1409 size=700x114 on=G04
2026-12-02 13:07:15 UTC  APPLY  places=10 changed=9 page_sha256=6f4bde0086e58747e3943520e2c12abddb056a5c866996cf2edfe4690c95a467 answers_sha256=d54adbc29955abffebe34a3bb988fef8af34be6e68ba608a1eabb7ae3dc5bf99 unknown_commands=0
2026-12-02 13:07:15 UTC  DONE  all conditions hold
2026-12-02 13:10:09 UTC  DONE  all conditions hold
```
