# How the run worked: Q23_07_23_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_07_23_060

Page: cote 23, scan 60. Written by tools/done.py from out/progress.log, 2026-12-02 13:49:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:37:19 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=23
2026-12-02 13:39:29 UTC  CROP  P01 P01_c01.jpg scan_box=803,381,953,459 size=700x364
2026-12-02 13:39:29 UTC  CROP  P04 P04_c01.jpg scan_box=847,569,909,634 size=668x700
2026-12-02 13:39:29 UTC  CROP  P06 P06_c01.jpg scan_box=480,642,614,700 size=700x303
2026-12-02 13:39:29 UTC  CROP  P07 P07_c01.jpg scan_box=1046,646,1113,707 size=700x637
2026-12-02 13:39:30 UTC  CROP  P08 P08_c01.jpg scan_box=61,827,128,900 size=642x700
2026-12-02 13:39:30 UTC  CROP  P09 P09_c01.jpg scan_box=927,825,1003,893 size=700x626
2026-12-02 13:39:30 UTC  CROP  P14 P14_c01.jpg scan_box=1319,1006,1427,1076 size=700x454
2026-12-02 13:39:30 UTC  CROP  P15 P15_c01.jpg scan_box=1498,1013,1612,1072 size=700x362
2026-12-02 13:39:30 UTC  CROP  P17 P17_c01.jpg scan_box=1515,1128,1717,1206 size=700x270 on=page.jpg
2026-12-02 13:39:30 UTC  CROP  P18 P18_c01.jpg scan_box=44,1321,121,1401 size=674x700
2026-12-02 13:39:30 UTC  CROP  P21 P21_c01.jpg scan_box=324,1780,555,1868 size=700x267
2026-12-02 13:39:31 UTC  CROP  P21 P21_c02.jpg scan_box=589,1777,690,1854 size=700x534
2026-12-02 13:39:31 UTC  CROP  P21 P21_c03.jpg scan_box=1008,1774,1141,1850 size=700x400
2026-12-02 13:39:31 UTC  CROP  P22 P22_c01.jpg scan_box=706,1909,785,1970 size=700x541
2026-12-02 13:39:31 UTC  CROP  P22 P22_c02.jpg scan_box=710,1970,803,2034 size=700x482
2026-12-02 13:39:31 UTC  CROP  P25 P25_c01.jpg scan_box=17,1422,270,1524 size=700x282 on=G04
2026-12-02 13:39:31 UTC  CROP  X01 X01_c01.jpg scan_box=23,1775,462,2175 size=700x638 on=page.jpg
2026-12-02 13:41:19 UTC  READINGS  places=14 letters=26 seen_sha256=8fad3e421e5f35ed6273dfa964a253183578be61f2e5a5eb4f19a3ca573488d7
2026-12-02 13:46:38 UTC  APPLY  places=14 changed=4 page_sha256=f9031df8d997faad1ef8116ef6d106f1f4ac0aa2474936c78f0f67eb0a5608fc answers_sha256=a48301b00a18358105512e4a2c0467f57a0b6583149a277b028eb51b6e5dd678 unknown_commands=0
2026-12-02 13:46:38 UTC  DONE  all conditions hold
2026-12-02 13:49:20 UTC  DONE  all conditions hold
```
