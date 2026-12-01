# How the run worked: N34_05_34_066

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_05_34_066

Page: cote 34, scan 66. Written by tools/done.py from out/progress.log, 2026-12-01 18:11:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 4 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:53:08 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=12
2026-12-01 17:53:57 UTC  CROP  P01 P01_c01.jpg scan_box=1169,40,1307,112 size=700x365
2026-12-01 17:54:01 UTC  CROP  P01 P01_c02.jpg scan_box=1295,44,1401,113 size=700x456
2026-12-01 17:54:02 UTC  CROP  P02 P02_c01.jpg scan_box=969,164,1076,234 size=700x458
2026-12-01 17:54:02 UTC  CROP  P05 P05_c01.jpg scan_box=539,290,867,368 size=700x166
2026-12-01 17:54:03 UTC  CROP  P07 P07_c01.jpg scan_box=1555,324,1658,395 size=700x483
2026-12-01 17:54:03 UTC  CROP  P10 P10_c01.jpg scan_box=942,555,1119,624 size=700x273
2026-12-01 17:54:04 UTC  CROP  P13 P13_c01.jpg scan_box=833,735,1058,839 size=700x324
2026-12-01 17:54:04 UTC  CROP  P18 P18_c01.jpg scan_box=326,1357,463,1433 size=700x388
2026-12-01 17:54:04 UTC  CROP  P21 P21_c01.jpg scan_box=1339,1398,1523,1469 size=700x270
2026-12-01 17:54:05 UTC  CROP  P24 P24_c01.jpg scan_box=727,1566,921,1641 size=700x271
2026-12-01 17:54:37 UTC  READINGS  places=9 letters=18 seen_sha256=da91ccc0fb0a70f54a6790f8a58aef1fbc1ce150b56827cd6f08dcb8d27a2bb3
2026-12-01 17:55:17 UTC  CROP  P18 P18_c02.jpg scan_box=373,1342,620,1430 size=700x249
2026-12-01 17:56:03 UTC  APPLY  places=9 changed=2 page_sha256=29720032e3bd9edc4cd8bb64add440ffbe8fff70b99a9a81dcddd4d3e27eb02f answers_sha256=0ffeaa1279fe2923c36700328630b2275ec5635368f437988044951b0f124bb3 unknown_commands=0
2026-12-01 17:56:03 UTC  DONE  all conditions hold
2026-12-01 18:11:07 UTC  DONE  all conditions hold
```
