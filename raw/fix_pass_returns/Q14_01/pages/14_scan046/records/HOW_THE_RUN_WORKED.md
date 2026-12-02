# How the run worked: Q14_01_14_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_01_14_046

Page: cote 14, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 13:25:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 1 |

| decided by | places |
|---|---|
| PAGE | 3 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:59:06 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-02 12:59:37 UTC  CROP  P01 P01_c01.jpg scan_box=1303,306,1550,377 size=700x201
2026-12-02 12:59:37 UTC  CROP  P01 P01_c02.jpg scan_box=224,357,401,419 size=700x245
2026-12-02 12:59:38 UTC  CROP  P02 P02_c01.jpg scan_box=1036,360,1143,418 size=700x379
2026-12-02 12:59:38 UTC  CROP  P03 P03_c01.jpg scan_box=1426,370,1553,432 size=700x342
2026-12-02 12:59:38 UTC  CROP  P04 P04_c01.jpg scan_box=1195,809,1313,868 size=700x350
2026-12-02 12:59:39 UTC  CROP  P04 P04_c02.jpg scan_box=1389,808,1580,866 size=700x213
2026-12-02 12:59:39 UTC  CROP  P05 P05_c01.jpg scan_box=220,906,325,965 size=700x393
2026-12-02 12:59:40 UTC  CROP  P05 P05_c02.jpg scan_box=399,905,550,967 size=700x287
2026-12-02 12:59:40 UTC  CROP  P06 P06_c01.jpg scan_box=489,958,643,1015 size=700x259
2026-12-02 12:59:40 UTC  CROP  P07 P07_c01.jpg scan_box=1018,959,1124,1017 size=700x383
2026-12-02 12:59:40 UTC  CROP  P08 P08_c01.jpg scan_box=431,1005,554,1064 size=700x336
2026-12-02 12:59:41 UTC  CROP  P09 P09_c01.jpg scan_box=910,1008,983,1065 size=700x547
2026-12-02 12:59:41 UTC  CROP  P10 P10_c01.jpg scan_box=749,1595,802,1638 size=700x568
2026-12-02 12:59:41 UTC  CROP  P11 P11_c01.jpg scan_box=908,1695,958,1737 size=700x588
2026-12-02 13:00:06 UTC  READINGS  places=11 letters=22 seen_sha256=71a9ff9f6beca7c8fd4f72ecb7b35afa41a02f8c30488eceabdaf171c2d9a837
2026-12-02 13:01:25 UTC  APPLY  places=11 changed=1 page_sha256=4a76d3c2df5a13218b84a38bab7f3766f404fd6fff180da314109bf1b436b2f0 answers_sha256=97e3e2e5998bdc35685c18373353cdc2d76219e20b386dbfaeda9d098cd9325b unknown_commands=0
2026-12-02 13:01:25 UTC  DONE  all conditions hold
2026-12-02 13:25:02 UTC  DONE  all conditions hold
```
