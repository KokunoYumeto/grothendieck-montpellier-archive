# How the run worked: Q12s_01_12_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_01_12_005

Page: cote 12, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 15:48:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 2 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 2 |
| low | 6 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:41:41 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=19
2026-12-02 15:42:45 UTC  CROP  P01 P01_c01.jpg scan_box=1146,233,1452,324 size=700x208
2026-12-02 15:42:45 UTC  CROP  P01 P01_c02.jpg scan_box=365,227,1155,320 size=700x82
2026-12-02 15:42:45 UTC  CROP  P03 P03_c01.jpg scan_box=412,527,568,622 size=700x426
2026-12-02 15:42:45 UTC  CROP  P04 P04_c01.jpg scan_box=1371,611,1552,690 size=700x306
2026-12-02 15:42:45 UTC  CROP  P05 P05_c01.jpg scan_box=814,729,947,819 size=700x474
2026-12-02 15:42:45 UTC  CROP  P10 P10_c01.jpg scan_box=1063,1644,1204,1726 size=700x407
2026-12-02 15:42:46 UTC  CROP  P11 P11_c01.jpg scan_box=985,1649,1365,1770 size=700x223
2026-12-02 15:42:46 UTC  CROP  P12 P12_c01.jpg scan_box=1073,1746,1543,1833 size=700x130
2026-12-02 15:42:46 UTC  CROP  P15 P15_c01.jpg scan_box=1584,1867,1657,1935 size=700x652
2026-12-02 15:42:46 UTC  CROP  P18 P18_c01.jpg scan_box=523,2029,755,2115 size=700x259
2026-12-02 15:42:46 UTC  CROP  P23 P23_c01.jpg scan_box=3,766,277,1291 size=365x700 on=page.jpg
2026-12-02 15:42:46 UTC  CROP  P25 P25_c01.jpg scan_box=1210,2008,1657,2125 size=700x183 on=G04
2026-12-02 15:42:46 UTC  CROP  P13 P13_c01.jpg scan_box=387,1885,433,1927 size=700x639
2026-12-02 15:42:47 UTC  CROP  P14 P14_c01.jpg scan_box=549,1880,605,1925 size=700x562
2026-12-02 15:43:27 UTC  CROP  X01 X01_c01.jpg scan_box=1105,64,1638,251 size=700x246 on=page.jpg
2026-12-02 15:45:00 UTC  READINGS  places=13 letters=15 seen_sha256=f2e17d6a388d4f92c71ebe09bcb1eca7d68efa0d30dfd325a61167f43874a1fc
2026-12-02 15:48:24 UTC  APPLY  places=13 changed=5 page_sha256=57b2023d5779531673ad035d43798302895f0849b8ab03703c83a80d4d9d78d9 answers_sha256=e4ab0b80e85eae9e90168fa7d9ff959da866f994d95f9c8756b31b75a74488f0 unknown_commands=0
2026-12-02 15:48:24 UTC  DONE  all conditions hold
```
