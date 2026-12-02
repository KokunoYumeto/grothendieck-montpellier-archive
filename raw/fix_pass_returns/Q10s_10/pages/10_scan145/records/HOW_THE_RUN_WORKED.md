# How the run worked: Q10s_10_10_145

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q10s_10_10_145

Page: cote 10, scan 145. Written by tools/done.py from out/progress.log, 2026-12-02 16:03:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| mine | 5 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 4 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:43:43 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=23
2026-12-02 15:45:06 UTC  CROP  P01 P01_c01.jpg scan_box=359,66,1020,139 size=700x77
2026-12-02 15:45:06 UTC  CROP  P05 P05_c01.jpg scan_box=1204,242,1528,314 size=700x156
2026-12-02 15:45:06 UTC  CROP  P06 P06_c01.jpg scan_box=293,326,475,395 size=700x265
2026-12-02 15:45:06 UTC  CROP  P09 P09_c01.jpg scan_box=711,493,1082,584 size=700x172
2026-12-02 15:45:06 UTC  CROP  P16 P16_c01.jpg scan_box=353,1296,448,1364 size=700x501
2026-12-02 15:45:06 UTC  CROP  P19 P19_c01.jpg scan_box=694,1572,1191,1662 size=700x127
2026-12-02 15:45:07 UTC  CROP  P20 P20_c01.jpg scan_box=1458,1616,1651,1695 size=700x287
2026-12-02 15:45:07 UTC  CROP  P20 P20_c02.jpg scan_box=906,1770,1243,1844 size=700x154
2026-12-02 15:45:07 UTC  CROP  P21 P21_c01.jpg scan_box=1109,1938,1405,2022 size=700x199
2026-12-02 15:45:07 UTC  CROP  P22 P22_c01.jpg scan_box=1022,2043,1235,2095 size=700x171
2026-12-02 15:45:07 UTC  CROP  P24 P24_c01.jpg scan_box=11,22,375,503 size=530x700
2026-12-02 15:45:07 UTC  CROP  P25 P25_c01.jpg scan_box=18,268,356,745 size=496x700
2026-12-02 15:45:08 UTC  CROP  P26 P26_c01.jpg scan_box=15,555,340,968 size=551x700
2026-12-02 15:45:08 UTC  CROP  P28 P28_c01.jpg scan_box=26,2019,163,2122 size=700x526
2026-12-02 15:45:08 UTC  CROP  P18 P18_c01.jpg scan_box=685,1486,1437,1567 size=700x75 on=G04
2026-12-02 15:45:32 UTC  CROP  P10 P10_c01.jpg scan_box=297,584,415,659 size=700x445 on=G02
2026-12-02 15:45:32 UTC  CROP  P06 P06_c02.jpg scan_box=403,327,525,385 size=700x333
2026-12-02 15:46:09 UTC  READINGS  places=14 letters=16 seen_sha256=0f2ec7dfb726d4fc31be5e3144d67e612453aa86c647d0fb2be32f044098d503
2026-12-02 15:46:58 UTC  CROP  X01 X01_c01.jpg scan_box=928,131,1060,211 size=700x424 on=G01
2026-12-02 15:48:10 UTC  APPLY  places=14 changed=13 page_sha256=ad6269a85e53b7c5d15828eb91358760e6bd97788a6a4a228d893df4bb532838 answers_sha256=0174123ac911d2c65586bc4f0be5bb3d36148d237ce54a4cd1967a7b981c89cf unknown_commands=0
2026-12-02 15:48:10 UTC  DONE  all conditions hold
2026-12-02 16:03:00 UTC  DONE  all conditions hold
```
