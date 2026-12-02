# How the run worked: Q106_02_106_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q106_02_106_014

Page: cote 106, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:08:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 4 |
| open | 11 |

| decided by | places |
|---|---|
| INK | 6 |
| SKELETON | 4 |
| STROKE | 11 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |
| medium | 10 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 16 |
| kept, on a close-up | 7 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:40:33 UTC  PLACES  places=21 pictures=5 his=0 placed_by_map=25
2026-12-02 11:42:07 UTC  CROP  P01 P01_c01.jpg scan_box=525,207,1014,304 size=700x139
2026-12-02 11:42:08 UTC  CROP  P02 P02_c01.jpg scan_box=837,314,1139,401 size=700x202
2026-12-02 11:42:08 UTC  CROP  P03 P03_c01.jpg scan_box=824,983,1229,1201 size=700x377
2026-12-02 11:42:08 UTC  CROP  P03 P03_c02.jpg scan_box=880,836,1253,1009 size=700x325
2026-12-02 11:42:09 UTC  CROP  P04 P04_c01.jpg scan_box=714,1212,1215,1338 size=700x176
2026-12-02 11:42:09 UTC  CROP  P05 P05_c01.jpg scan_box=750,1507,1274,1741 size=700x313
2026-12-02 11:42:09 UTC  CROP  P06 P06_c01.jpg scan_box=1017,1692,1239,1786 size=700x296
2026-12-02 11:42:09 UTC  CROP  P07 P07_c01.jpg scan_box=871,1729,1543,1835 size=700x110
2026-12-02 11:42:09 UTC  CROP  P08 P08_c01.jpg scan_box=1063,1922,1363,2093 size=700x399
2026-12-02 11:42:10 UTC  CROP  P10 P10_c01.jpg scan_box=1933,1978,2171,2130 size=700x447
2026-12-02 11:42:10 UTC  CROP  P11 P11_c01.jpg scan_box=725,2184,1215,2463 size=700x399
2026-12-02 11:42:10 UTC  CROP  P12 P12_c01.jpg scan_box=1647,2188,1760,2299 size=700x688
2026-12-02 11:42:10 UTC  CROP  P14 P14_c01.jpg scan_box=1398,2356,1604,2476 size=700x408
2026-12-02 11:42:11 UTC  CROP  P15 P15_c01.jpg scan_box=1883,2409,2134,2508 size=700x276
2026-12-02 11:42:11 UTC  CROP  P19 P19_c01.jpg scan_box=1566,2585,1809,2673 size=700x253
2026-12-02 11:42:12 UTC  CROP  P21 P21_c01.jpg scan_box=802,2678,1025,2745 size=700x210
2026-12-02 11:42:12 UTC  CROP  P22 P22_c01.jpg scan_box=1606,2670,1776,2753 size=700x342
2026-12-02 11:42:13 UTC  CROP  P24 P24_c01.jpg scan_box=430,2779,763,2868 size=700x187
2026-12-02 11:42:14 UTC  CROP  P25 P25_c01.jpg scan_box=899,2756,2139,2843 size=700x49
2026-12-02 11:42:15 UTC  CROP  P26 P26_c01.jpg scan_box=25,281,563,820 size=699x700 on=G02
2026-12-02 11:42:15 UTC  CROP  P26 P26_c02.jpg scan_box=21,705,541,1241 size=679x700 on=G02
2026-12-02 11:42:15 UTC  CROP  P27 P27_c01.jpg scan_box=38,2180,738,2544 size=700x364 on=G04
2026-12-02 11:43:39 UTC  CROP  P26 P26_c03.jpg scan_box=22,1211,368,1732 size=465x700 on=G03
2026-12-02 11:43:39 UTC  CROP  P25 P25_c02.jpg scan_box=1016,2764,1604,2849 size=700x101
2026-12-02 11:44:29 UTC  READINGS  places=21 letters=40 seen_sha256=89ec660dc566e2eba8278161e324e718a883251d5a05c0958b88746c3f3782bc
2026-12-02 11:46:38 UTC  CROP  P24 P24_c02.jpg scan_box=251,2745,444,2913 size=700x609
2026-12-02 11:46:39 UTC  CROP  X01 X01_c01.jpg scan_box=1563,1047,1859,1153 size=700x251 on=G03
2026-12-02 11:46:39 UTC  CROP  X02 X02_c01.jpg scan_box=277,2594,466,2689 size=700x352 on=G05
2026-12-02 11:46:39 UTC  CROP  X03 X03_c01.jpg scan_box=1538,1729,1795,1818 size=700x242 on=G04
2026-12-02 11:54:56 UTC  APPLY  places=21 changed=16 page_sha256=4b2f436454334286f113f01984d46b09a572944ac3ecf8b8023ad078d5b6e24d answers_sha256=fd7643e25098e1ce988d579fcc5a91f9ca7b06c29ce8b023f3a3a9d018958042 unknown_commands=0
2026-12-02 11:54:56 UTC  DONE  all conditions hold
2026-12-02 12:04:09 UTC  APPLY  places=21 changed=16 page_sha256=4b2f436454334286f113f01984d46b09a572944ac3ecf8b8023ad078d5b6e24d answers_sha256=502f462243a5d5c56d927e8966244ed6ef1d723975920a5a0fb92a5892be2be6 unknown_commands=0
2026-12-02 12:04:09 UTC  DONE  all conditions hold
2026-12-02 12:05:35 UTC  APPLY  places=21 changed=16 page_sha256=13d5c94137721c18be996649d862e16fe6fc18116f6bb0662a2876bbdf5abe73 answers_sha256=a8edb40e27bf0336b1ae7a2064dd2f3ee98c3ecaa56de859b71564466769ce06 unknown_commands=0
2026-12-02 12:05:35 UTC  DONE  all conditions hold
2026-12-02 12:08:37 UTC  DONE  all conditions hold
```
