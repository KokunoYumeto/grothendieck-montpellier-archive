# How the run worked: Q111_02_111_008

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q111_02_111_008

Page: cote 111, scan 8. Written by tools/done.py from out/progress.log, 2026-12-02 09:28:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 22 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

22 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 14 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SENSE | 3 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 6 |
| low | 5 |
| medium | 11 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 11 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:50:53 UTC  PLACES  places=22 pictures=8 his=0 placed_by_map=23
2026-12-02 08:53:00 UTC  CROP  P01 P01_c01.jpg scan_box=1439,220,1685,276 size=700x159
2026-12-02 08:53:00 UTC  CROP  P02 P02_c01.jpg scan_box=959,358,1040,430 size=700x622
2026-12-02 08:53:01 UTC  CROP  P06 P06_c01.jpg scan_box=1544,860,1686,927 size=700x330
2026-12-02 08:53:01 UTC  CROP  P07 P07_c01.jpg scan_box=1258,937,1357,987 size=700x354
2026-12-02 08:53:01 UTC  CROP  P08 P08_c01.jpg scan_box=1534,940,1686,993 size=700x244
2026-12-02 08:53:01 UTC  CROP  P09 P09_c01.jpg scan_box=357,1037,650,1127 size=700x215
2026-12-02 08:53:01 UTC  CROP  P10 P10_c01.jpg scan_box=1134,1078,1334,1131 size=700x186
2026-12-02 08:53:01 UTC  CROP  P11 P11_c01.jpg scan_box=422,1151,673,1205 size=700x151
2026-12-02 08:53:02 UTC  CROP  P13 P13_c01.jpg scan_box=760,1226,899,1272 size=700x232
2026-12-02 08:53:02 UTC  CROP  P15 P15_c01.jpg scan_box=1551,1445,1686,1498 size=700x275
2026-12-02 08:53:02 UTC  CROP  P16 P16_c01.jpg scan_box=1460,1509,1686,1569 size=700x186
2026-12-02 08:53:02 UTC  CROP  P17 P17_c01.jpg scan_box=757,1649,1114,1712 size=700x124
2026-12-02 08:53:02 UTC  CROP  P19 P19_c01.jpg scan_box=459,1726,847,1785 size=700x106
2026-12-02 08:53:02 UTC  CROP  P20 P20_c01.jpg scan_box=1496,1724,1686,1788 size=700x236
2026-12-02 08:53:03 UTC  CROP  P21 P21_c01.jpg scan_box=577,1797,735,1862 size=700x288
2026-12-02 08:53:03 UTC  CROP  P22 P22_c01.jpg scan_box=1510,1874,1686,1928 size=700x215
2026-12-02 08:53:03 UTC  CROP  P24 P24_c01.jpg scan_box=127,3,663,140 size=700x179 on=page.jpg
2026-12-02 08:53:03 UTC  CROP  P24 P24_c02.jpg scan_box=635,3,1187,140 size=700x174 on=page.jpg
2026-12-02 08:53:03 UTC  CROP  P24 P24_c03.jpg scan_box=1154,3,1678,140 size=700x183 on=page.jpg
2026-12-02 08:53:03 UTC  CROP  P25 P25_c01.jpg scan_box=18,976,232,1338 size=414x700
2026-12-02 08:53:03 UTC  CROP  P25 P25_c02.jpg scan_box=18,1282,229,1680 size=371x700
2026-12-02 08:53:04 UTC  CROP  P26 P26_c01.jpg scan_box=175,1187,705,1265 size=700x103 on=G05
2026-12-02 08:53:04 UTC  CROP  P26 P26_c02.jpg scan_box=672,1187,1222,1264 size=700x98 on=G05
2026-12-02 08:53:04 UTC  CROP  P26 P26_c03.jpg scan_box=1171,1158,1686,1260 size=700x139 on=G05
2026-12-02 08:53:04 UTC  CROP  P27 P27_c01.jpg scan_box=44,1920,186,2065 size=686x700 on=G07
2026-12-02 08:55:19 UTC  READINGS  places=22 letters=38 seen_sha256=ed275ef9798dc4038ca3d8b7e8739e7da0fe320b27c485c9e982a7e7b7f17020
2026-12-02 08:58:36 UTC  APPLY  places=22 changed=10 page_sha256=ae4f8c80c7c28075607f1eb6ca7f23b251c1c733713a2678a143e32e12a09d49 answers_sha256=97fffb29d0e8d003f268ab0b8d11b64a5dd0c68598ca5a66b6adf5c4e3e52eb4 unknown_commands=0
2026-12-02 08:58:36 UTC  DONE  all conditions hold
2026-12-02 09:19:52 UTC  APPLY  places=22 changed=10 page_sha256=ae4f8c80c7c28075607f1eb6ca7f23b251c1c733713a2678a143e32e12a09d49 answers_sha256=d2dca032e38f45d82d09e855a6b49e6f0ededda1fa3f5286f1488a4a80722d1b unknown_commands=0
2026-12-02 09:19:52 UTC  DONE  all conditions hold
2026-12-02 09:28:57 UTC  DONE  all conditions hold
```
