# How the run worked: Q142s_07_142_050

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_07_142_050

Page: cote 142, scan 50. Written by tools/done.py from out/progress.log, 2026-12-02 15:51:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 22 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 4 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 11 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 2 |
| low | 4 |
| medium | 13 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 13 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:42 UTC  PLACES  places=19 pictures=4 his=0 placed_by_map=12
2026-12-02 15:45:02 UTC  CROP  P01 P01_c01.jpg scan_box=519,125,595,194 size=700x636
2026-12-02 15:45:03 UTC  CROP  P39 P39_c01.jpg scan_box=158,589,247,649 size=700x472
2026-12-02 15:45:03 UTC  CROP  P42 P42_c01.jpg scan_box=259,727,339,801 size=700x648
2026-12-02 15:45:03 UTC  CROP  P45 P45_c01.jpg scan_box=681,614,758,674 size=700x545
2026-12-02 15:45:03 UTC  CROP  P47 P47_c01.jpg scan_box=676,729,746,797 size=700x680
2026-12-02 15:45:03 UTC  CROP  P48 P48_c01.jpg scan_box=786,704,874,773 size=700x549
2026-12-02 15:45:04 UTC  CROP  P52 P52_c01.jpg scan_box=475,448,584,533 size=700x546
2026-12-02 15:45:04 UTC  CROP  P53 P53_c01.jpg scan_box=376,572,559,634 size=700x237
2026-12-02 15:45:04 UTC  CROP  P57 P57_c01.jpg scan_box=483,468,589,566 size=700x647
2026-12-02 15:45:04 UTC  CROP  P58 P58_c01.jpg scan_box=1070,299,1644,423 size=700x151
2026-12-02 15:45:04 UTC  CROP  P60 P60_c01.jpg scan_box=1051,531,1605,616 size=700x107
2026-12-02 15:45:04 UTC  CROP  P61 P61_c01.jpg scan_box=1041,627,1578,709 size=700x107
2026-12-02 15:45:23 UTC  CROP  P58 P58_c02.jpg scan_box=1065,120,1679,312 size=700x219
2026-12-02 15:45:23 UTC  CROP  P64 P64_c01.jpg scan_box=578,1153,968,1257 size=700x187
2026-12-02 15:45:23 UTC  CROP  P66 P66_c01.jpg scan_box=1212,1212,1513,1319 size=700x249
2026-12-02 15:45:23 UTC  CROP  P68 P68_c01.jpg scan_box=770,1807,1566,1912 size=700x92
2026-12-02 15:45:24 UTC  CROP  P69 P69_c01.jpg scan_box=335,1928,1040,2215 size=700x285
2026-12-02 15:45:24 UTC  CROP  P70 P70_c01.jpg scan_box=10,1051,550,1379 size=700x425 on=G02
2026-12-02 15:45:24 UTC  CROP  P71 P71_c01.jpg scan_box=15,1676,313,1991 size=662x700 on=G04
2026-12-02 15:45:24 UTC  CROP  P69 P69_c02.jpg scan_box=324,2165,1097,2332 size=700x151
2026-12-02 15:45:24 UTC  CROP  P74 P74_c01.jpg scan_box=48,2259,132,2332 size=700x608 on=G04
2026-12-02 15:46:21 UTC  CROP  P70 P70_c02.jpg scan_box=10,1314,356,1613 size=700x605 on=G02
2026-12-02 15:47:23 UTC  READINGS  places=19 letters=20 seen_sha256=c026c5c1ef05cfbc4b2eaa15ec660020b104ca2e76160fb04f58deb39208e172
2026-12-02 15:48:25 UTC  CROP  P57 P57_c02.jpg scan_box=343,497,415,551 size=700x525
2026-12-02 15:51:02 UTC  APPLY  places=19 changed=6 page_sha256=c53e49bb54a970b21aa50b1cc532f85359a6b822d8c6640df4e8c4583f5559eb answers_sha256=bbba3272ef2dcba69e9448948e401ef52eb33e4b00d848a67cc7f08bf4197f2d unknown_commands=0
2026-12-02 15:51:02 UTC  DONE  all conditions hold
```
