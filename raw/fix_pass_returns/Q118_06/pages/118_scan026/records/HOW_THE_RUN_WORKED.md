# How the run worked: Q118_06_118_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_06_118_026

Page: cote 118, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 10:08:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 1 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 10 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:56:45 UTC  PLACES  places=17 pictures=4 his=0 placed_by_map=23
2026-12-02 09:58:12 UTC  CROP  P01 P01_c01.jpg scan_box=1091,86,1404,181 size=700x212
2026-12-02 09:58:12 UTC  CROP  P04 P04_c01.jpg scan_box=263,487,539,583 size=700x243
2026-12-02 09:58:12 UTC  CROP  P05 P05_c01.jpg scan_box=1452,445,1763,544 size=700x223
2026-12-02 09:58:13 UTC  CROP  P07 P07_c01.jpg scan_box=1013,537,1445,662 size=700x203
2026-12-02 09:58:13 UTC  CROP  P09 P09_c01.jpg scan_box=456,818,1309,990 size=700x141
2026-12-02 09:58:13 UTC  CROP  P10 P10_c01.jpg scan_box=1352,818,1723,926 size=700x204
2026-12-02 09:58:13 UTC  CROP  P12 P12_c01.jpg scan_box=1320,938,1622,1062 size=700x287
2026-12-02 09:58:13 UTC  CROP  P13 P13_c01.jpg scan_box=270,1053,423,1143 size=700x412
2026-12-02 09:58:13 UTC  CROP  P14 P14_c01.jpg scan_box=268,1399,442,1487 size=700x354
2026-12-02 09:58:13 UTC  CROP  P18 P18_c01.jpg scan_box=1189,1469,1641,1555 size=700x133
2026-12-02 09:58:14 UTC  CROP  P18 P18_c02.jpg scan_box=286,1613,595,1748 size=700x306
2026-12-02 09:58:14 UTC  CROP  P19 P19_c01.jpg scan_box=1422,1572,1664,1642 size=700x202
2026-12-02 09:58:14 UTC  CROP  P21 P21_c01.jpg scan_box=1264,1770,1749,1873 size=700x149
2026-12-02 09:58:14 UTC  CROP  P22 P22_c01.jpg scan_box=308,1898,630,2029 size=700x285
2026-12-02 09:58:14 UTC  CROP  P24 P24_c01.jpg scan_box=1353,50,1613,123 size=700x197 on=G01
2026-12-02 09:58:14 UTC  CROP  P26 P26_c01.jpg scan_box=15,167,279,670 size=367x700 on=page.jpg
2026-12-02 09:58:14 UTC  CROP  P26 P26_c02.jpg scan_box=15,609,267,1032 size=417x700 on=page.jpg
2026-12-02 09:58:15 UTC  CROP  P27 P27_c01.jpg scan_box=27,996,263,1303 size=538x700 on=page.jpg
2026-12-02 09:59:39 UTC  READINGS  places=17 letters=33 seen_sha256=608e6df2d0bb8fe84166a88dde5ce68bcde8780dcb910060844aaaf3f416ed5e
2026-12-02 10:01:25 UTC  CROP  P09 P09_c02.jpg scan_box=719,851,1005,932 size=700x198
2026-12-02 10:01:25 UTC  CROP  P28 P28_c01.jpg scan_box=49,946,155,1049 size=700x680 on=G02
2026-12-02 10:04:46 UTC  APPLY  places=17 changed=9 page_sha256=d6b9d041e7bc25550517fc51800e49d93323d660fe2bfb146a600067a70804f9 answers_sha256=523c1df672092e5fb6f3f7e6856c08346d58036959d4c6ad9c3145a120ebda51 unknown_commands=0
2026-12-02 10:04:46 UTC  DONE  all conditions hold
2026-12-02 10:07:33 UTC  DONE  all conditions hold
2026-12-02 10:08:41 UTC  DONE  all conditions hold
```
