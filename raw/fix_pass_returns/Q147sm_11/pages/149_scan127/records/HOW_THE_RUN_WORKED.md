# How the run worked: Q147sm_11_149_127

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q147sm_11_149_127

Page: cote 149, scan 127. Written by tools/done.py from out/progress.log, 2026-12-02 15:59:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:52:56 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=17
2026-12-02 15:54:18 UTC  CROP  P01 P01_c01.jpg scan_box=259,51,579,191 size=700x306 on=page.jpg
2026-12-02 15:54:18 UTC  CROP  P08 P08_c01.jpg scan_box=832,1037,1256,1144 size=700x177
2026-12-02 15:54:18 UTC  CROP  P12 P12_c01.jpg scan_box=809,1525,1113,1649 size=700x286
2026-12-02 15:54:18 UTC  CROP  P13 P13_c01.jpg scan_box=1247,1631,1366,1731 size=700x588
2026-12-02 15:54:18 UTC  CROP  P14 P14_c01.jpg scan_box=1473,1650,1651,1739 size=700x350
2026-12-02 15:54:18 UTC  CROP  P15 P15_c01.jpg scan_box=775,1848,1107,1948 size=700x211
2026-12-02 15:54:18 UTC  CROP  P16 P16_c01.jpg scan_box=1012,1944,1230,2044 size=700x321
2026-12-02 15:54:19 UTC  CROP  P17 P17_c01.jpg scan_box=719,2050,1055,2164 size=700x238
2026-12-02 15:54:19 UTC  CROP  P19 P19_c01.jpg scan_box=0,494,471,1109 size=536x700 on=page.jpg
2026-12-02 15:54:19 UTC  CROP  P19 P19_c02.jpg scan_box=0,1012,439,1647 size=484x700 on=page.jpg
2026-12-02 15:54:19 UTC  CROP  P19 P19_c03.jpg scan_box=0,1567,435,2213 size=471x700 on=page.jpg
2026-12-02 15:56:10 UTC  READINGS  places=10 letters=12 seen_sha256=d0b2256a8b13bbd3cd23bc3a2e93aff833ef11e243fae3b875fd6eedc807402b
2026-12-02 15:57:30 UTC  CROP  P17 P17_c02.jpg scan_box=822,2111,927,2163 size=700x347
2026-12-02 15:57:30 UTC  CROP  P08 P08_c02.jpg scan_box=832,1028,1479,1142 size=700x123
2026-12-02 15:57:30 UTC  CROP  P19 P19_c04.jpg scan_box=7,1615,379,1998 size=680x700 on=page.jpg
2026-12-02 15:59:57 UTC  APPLY  places=10 changed=5 page_sha256=ded99d22e58c6a93c1e252b10563db72266ae3cfb5992cc95659e60f6e5a28a9 answers_sha256=3ab641617cd031cbe4cd45325560f678ab84762ae02b4c88ea42e3511bace6d1 unknown_commands=0
2026-12-02 15:59:57 UTC  DONE  all conditions hold
```
