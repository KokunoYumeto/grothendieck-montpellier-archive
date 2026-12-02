# How the run worked: Q91_02_91_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_02_91_011

Page: cote 91, scan 11. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:43:40 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=25
2026-12-02 11:45:30 UTC  CROP  P01 P01_c01.jpg scan_box=211,22,550,109 size=700x180
2026-12-02 11:45:30 UTC  CROP  P05 P05_c01.jpg scan_box=771,567,1000,636 size=700x211
2026-12-02 11:45:31 UTC  CROP  P06 P06_c01.jpg scan_box=1346,652,1570,720 size=700x212
2026-12-02 11:45:31 UTC  CROP  P07 P07_c01.jpg scan_box=324,773,657,862 size=700x187
2026-12-02 11:45:31 UTC  CROP  P08 P08_c01.jpg scan_box=694,755,863,838 size=700x344
2026-12-02 11:45:31 UTC  CROP  P09 P09_c01.jpg scan_box=450,863,764,984 size=700x270
2026-12-02 11:45:31 UTC  CROP  P09 P09_c02.jpg scan_box=911,831,1036,913 size=700x459
2026-12-02 11:45:32 UTC  CROP  P10 P10_c01.jpg scan_box=1552,976,1674,1095 size=700x683
2026-12-02 11:45:32 UTC  CROP  P11 P11_c01.jpg scan_box=797,1343,908,1397 size=700x341
2026-12-02 11:45:32 UTC  CROP  P12 P12_c01.jpg scan_box=1139,1326,1241,1398 size=700x494
2026-12-02 11:45:32 UTC  CROP  P13 P13_c01.jpg scan_box=1475,1510,1683,1581 size=700x239
2026-12-02 11:45:33 UTC  CROP  P14 P14_c01.jpg scan_box=1550,1578,1659,1635 size=700x366
2026-12-02 11:45:33 UTC  CROP  P15 P15_c01.jpg scan_box=736,1703,942,1774 size=700x241
2026-12-02 11:45:33 UTC  CROP  P21 P21_c01.jpg scan_box=731,1955,985,2023 size=700x187
2026-12-02 11:45:33 UTC  CROP  P26 P26_c01.jpg scan_box=34,1563,282,1686 size=700x347 on=G04
2026-12-02 11:46:48 UTC  READINGS  places=14 letters=24 seen_sha256=f3a23dd5cc5e66364d34117e7a940a559cada015dd7b91b7693866484ec7c948
2026-12-02 11:47:11 UTC  CROP  P01 P01_c02.jpg scan_box=586,31,885,93 size=700x145
2026-12-02 11:47:11 UTC  CROP  P26 P26_c02.jpg scan_box=183,1573,280,1652 size=700x570 on=G04
2026-12-02 11:49:32 UTC  APPLY  places=14 changed=9 page_sha256=e781549ff6d119bd0e129ab920ada58e62321851e687fa1e71a3f14bb9bbe0a5 answers_sha256=c1cac039b5f4e30c2421cb3b9e586c99087f21a4fff9ee8658547007a2d315fe unknown_commands=0
2026-12-02 11:49:32 UTC  DONE  all conditions hold
2026-12-02 13:08:45 UTC  DONE  all conditions hold
```
