# How the run worked: Q111_03_111_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_03_111_016

Page: cote 111, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 2 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 8 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:35:27 UTC  PLACES  places=15 pictures=7 his=0 placed_by_map=21
2026-12-02 09:37:41 UTC  CROP  P01 P01_c01.jpg scan_box=1130,366,1328,574 size=666x700
2026-12-02 09:37:41 UTC  CROP  P01 P01_c02.jpg scan_box=485,370,577,429 size=700x449
2026-12-02 09:37:41 UTC  CROP  P03 P03_c01.jpg scan_box=1257,653,1683,713 size=700x99
2026-12-02 09:37:41 UTC  CROP  P04 P04_c01.jpg scan_box=538,698,651,771 size=700x452
2026-12-02 09:37:41 UTC  CROP  P05 P05_c01.jpg scan_box=980,725,1082,788 size=700x432
2026-12-02 09:37:41 UTC  CROP  P09 P09_c01.jpg scan_box=1593,1009,1676,1073 size=700x540
2026-12-02 09:37:42 UTC  CROP  P11 P11_c01.jpg scan_box=1104,1369,1332,1429 size=700x184
2026-12-02 09:37:42 UTC  CROP  P12 P12_c01.jpg scan_box=1358,1434,1575,1499 size=700x210
2026-12-02 09:37:42 UTC  CROP  P13 P13_c01.jpg scan_box=565,1588,773,1647 size=700x199
2026-12-02 09:37:42 UTC  CROP  P14 P14_c01.jpg scan_box=1036,1680,1628,1760 size=700x95
2026-12-02 09:37:42 UTC  CROP  P15 P15_c01.jpg scan_box=1419,1772,1657,1819 size=700x138
2026-12-02 09:37:42 UTC  CROP  P18 P18_c01.jpg scan_box=1488,1942,1686,2003 size=700x216
2026-12-02 09:37:43 UTC  CROP  P21 P21_c01.jpg scan_box=685,2043,1058,2115 size=700x135
2026-12-02 09:37:43 UTC  CROP  P21 P21_c02.jpg scan_box=333,2052,706,2115 size=700x118
2026-12-02 09:37:43 UTC  CROP  P22 P22_c01.jpg scan_box=151,1621,300,1747 size=700x592 on=G05
2026-12-02 09:39:26 UTC  CROP  P13 P13_c02.jpg scan_box=1333,1497,1672,1566 size=700x142
2026-12-02 09:39:26 UTC  CROP  P21 P21_c03.jpg scan_box=784,2044,940,2112 size=700x305
2026-12-02 09:40:19 UTC  READINGS  places=15 letters=27 seen_sha256=34a1207906a3e3f71984cc09411ae8d579480ff6103addb27471fff62842b7db
2026-12-02 09:45:32 UTC  APPLY  places=15 changed=5 page_sha256=e13a5eafb34706ad39a68f14b88f592fad6e425604667a76b6761832f169f5e4 answers_sha256=cf3037d98d8071b6d9c938a877879e0072a3011b5193ead53c0ca0b25d468dd5 unknown_commands=0
2026-12-02 09:45:33 UTC  DONE  all conditions hold
2026-12-02 09:47:53 UTC  DONE  all conditions hold
```
