# How the run worked: FIXA98_78_089

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA98_78_089

Page: cote 78, scan 89. Written by tools/done.py from out/progress.log, 2026-12-01 15:38:52 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 3 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:21:58 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=5
2026-12-01 15:22:12 UTC  CROP  P02 P02_c01.jpg scan_box=1110,253,1435,347 size=700x202
2026-12-01 15:22:13 UTC  CROP  P02 P02_c02.jpg scan_box=1407,258,1672,344 size=700x227
2026-12-01 15:22:14 UTC  CROP  P04 P04_c01.jpg scan_box=645,678,813,813 size=700x562
2026-12-01 15:22:14 UTC  CROP  P04 P04_c02.jpg scan_box=991,686,1079,787 size=610x700
2026-12-01 15:22:15 UTC  CROP  P04 P04_c03.jpg scan_box=1358,681,1526,779 size=700x408
2026-12-01 15:22:16 UTC  CROP  P06 P06_c01.jpg scan_box=1334,1171,1435,1252 size=700x561
2026-12-01 15:22:17 UTC  CROP  P11 P11_c01.jpg scan_box=488,1689,576,1826 size=450x700
2026-12-01 15:22:18 UTC  CROP  P11 P11_c02.jpg scan_box=630,1690,742,1823 size=589x700
2026-12-01 15:22:20 UTC  CROP  P11 P11_c03.jpg scan_box=743,1689,835,1828 size=463x700
2026-12-01 15:22:21 UTC  CROP  P12 P12_c01.jpg scan_box=1088,1688,1271,1819 size=700x501
2026-12-01 15:22:40 UTC  READINGS  places=5 letters=9 seen_sha256=6adb03593fef5476bd36ebba6a388d104ab366324c2e37e96531e41e83ad277f
2026-12-01 15:23:21 UTC  APPLY  places=5 changed=4 page_sha256=c84f02580fabbd06486577a89ebf51c6d0695ac3865bf0565bd780293709ebe1 answers_sha256=8d2ce09eb8b410cc2b51e8b748dc94a5463b71216d7aa311f10ec5cf0dc4e1a6 unknown_commands=0
2026-12-01 15:23:21 UTC  DONE  all conditions hold
2026-12-01 15:38:52 UTC  DONE  all conditions hold
```
