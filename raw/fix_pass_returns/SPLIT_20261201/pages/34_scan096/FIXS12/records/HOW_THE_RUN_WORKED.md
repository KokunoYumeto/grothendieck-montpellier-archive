# How the run worked: FIXS12_34_096

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS12_34_096

Page: cote 34, scan 96. Written by tools/done.py from out/progress.log, 2026-12-01 15:22:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 7 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 2 |
| STROKE | 9 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 10:49:37 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=17
2026-12-01 10:50:12 UTC  CROP  P01 P01_c01.jpg scan_box=463,51,568,134 size=700x553
2026-12-01 10:50:14 UTC  CROP  P02 P02_c01.jpg scan_box=481,123,854,207 size=700x158
2026-12-01 10:50:15 UTC  CROP  P03 P03_c01.jpg scan_box=566,213,660,314 size=651x700
2026-12-01 10:50:16 UTC  CROP  P04 P04_c01.jpg scan_box=690,190,1271,268 size=700x94
2026-12-01 10:50:17 UTC  CROP  P04 P04_c02.jpg scan_box=859,192,951,262 size=700x533
2026-12-01 10:50:18 UTC  CROP  P05 P05_c01.jpg scan_box=702,242,889,306 size=700x240
2026-12-01 10:50:19 UTC  CROP  P06 P06_c01.jpg scan_box=1440,245,1554,304 size=700x362
2026-12-01 10:50:20 UTC  CROP  P07 P07_c01.jpg scan_box=379,380,545,491 size=700x468
2026-12-01 10:50:21 UTC  CROP  P08 P08_c01.jpg scan_box=597,369,856,489 size=700x324
2026-12-01 10:50:22 UTC  CROP  P08 P08_c02.jpg scan_box=816,404,1274,503 size=700x151
2026-12-01 10:50:23 UTC  CROP  P09 P09_c01.jpg scan_box=1077,628,1335,757 size=700x350
2026-12-01 10:50:24 UTC  CROP  P10 P10_c01.jpg scan_box=686,733,861,853 size=700x480
2026-12-01 10:50:25 UTC  CROP  P11 P11_c01.jpg scan_box=1009,723,1164,823 size=700x452
2026-12-01 10:50:26 UTC  CROP  P12 P12_c01.jpg scan_box=451,810,1057,944 size=700x155
2026-12-01 10:50:27 UTC  CROP  P13 P13_c01.jpg scan_box=1241,849,1285,936 size=354x700
2026-12-01 10:50:31 UTC  CROP  P14 P14_c01.jpg scan_box=1514,835,1647,940 size=700x553
2026-12-01 10:50:32 UTC  CROP  P14 P14_c02.jpg scan_box=273,966,512,1035 size=700x202 on=G04
2026-12-01 10:50:33 UTC  CROP  P15 P15_c01.jpg scan_box=1504,954,1612,1032 size=700x506
2026-12-01 10:50:34 UTC  CROP  P16 P16_c01.jpg scan_box=857,1118,1466,1210 size=700x106
2026-12-01 10:50:35 UTC  CROP  P17 P17_c01.jpg scan_box=683,1238,1041,1322 size=700x164
2026-12-01 10:51:15 UTC  READINGS  places=17 letters=31 seen_sha256=cfe09265deea91a03542b93e53332d967522fc61ff1241afe63c2650659525d8
2026-12-01 10:52:54 UTC  APPLY  places=17 changed=13 page_sha256=8cbaabde98833433c43d23093a2ad2eaabc552ebb104f88e73a5d4610b10acfc answers_sha256=f711ea00b63adf81cd30410efea14d5c6b850c63af622c287d6196697538d91d unknown_commands=0
2026-12-01 10:53:00 UTC  DONE  all conditions hold
2026-12-01 10:53:18 UTC  APPLY  places=17 changed=13 page_sha256=03a03b3cf3d4cbe55e6297882a9dcdcfd5b53969306a1e9f9d8e35e27a32978a answers_sha256=e25688d8bea81169493700e1053e95e68273bc8764d3c83d6ee0a475db9cb508 unknown_commands=0
2026-12-01 10:53:19 UTC  DONE  all conditions hold
2026-12-01 15:22:02 UTC  DONE  all conditions hold
```
