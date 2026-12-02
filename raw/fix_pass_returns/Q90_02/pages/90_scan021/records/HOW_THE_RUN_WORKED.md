# How the run worked: Q90_02_90_021

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q90_02_90_021

Page: cote 90, scan 21. Written by tools/done.py from out/progress.log, 2026-12-02 12:06:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 17 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

17 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 10 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 11 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:45:01 UTC  PLACES  places=17 pictures=8 his=0 placed_by_map=41
2026-12-02 11:47:07 UTC  CROP  P01 P01_c01.jpg scan_box=671,1997,759,2048 size=700x406 on=G08
2026-12-02 11:47:07 UTC  CROP  P03 P03_c01.jpg scan_box=807,1932,958,1982 size=700x232 on=G08
2026-12-02 11:47:07 UTC  CROP  P07 P07_c01.jpg scan_box=1167,1711,1221,1768 size=663x700 on=G07
2026-12-02 11:47:08 UTC  CROP  P08 P08_c01.jpg scan_box=76,1653,135,1714 size=677x700 on=G07
2026-12-02 11:47:08 UTC  CROP  P12 P12_c01.jpg scan_box=536,1472,593,1534 size=644x700 on=G07
2026-12-02 11:47:08 UTC  CROP  P13 P13_c01.jpg scan_box=749,1416,1335,1469 size=700x63 on=G06
2026-12-02 11:47:08 UTC  CROP  P22 P22_c01.jpg scan_box=840,938,882,999 size=482x700 on=G04
2026-12-02 11:47:08 UTC  CROP  P25 P25_c01.jpg scan_box=591,822,1260,876 size=700x57 on=G04
2026-12-02 11:47:09 UTC  CROP  P28 P28_c01.jpg scan_box=743,711,792,773 size=553x700 on=G03
2026-12-02 11:47:09 UTC  CROP  P29 P29_c01.jpg scan_box=660,698,743,774 size=700x641 on=G03
2026-12-02 11:47:09 UTC  CROP  P31 P31_c01.jpg scan_box=117,711,304,773 size=700x232 on=G03
2026-12-02 11:47:09 UTC  CROP  P32 P32_c01.jpg scan_box=993,627,1263,709 size=700x213 on=G03
2026-12-02 11:47:09 UTC  CROP  P33 P33_c01.jpg scan_box=775,643,883,701 size=700x376 on=G03
2026-12-02 11:47:10 UTC  CROP  P34 P34_c01.jpg scan_box=380,639,618,723 size=700x247 on=G03
2026-12-02 11:47:10 UTC  CROP  P37 P37_c01.jpg scan_box=254,467,554,556 size=700x208 on=G03
2026-12-02 11:47:10 UTC  CROP  P42 P42_c01.jpg scan_box=1339,1338,1594,1502 size=700x450 on=page.jpg
2026-12-02 11:47:10 UTC  CROP  P43 P43_c01.jpg scan_box=1323,338,1609,551 size=700x521 on=page.jpg
2026-12-02 11:48:16 UTC  READINGS  places=17 letters=17 seen_sha256=e9e48fe6d0b9bcd3734fbb9f5b751d841b6f6e0a4447db06125188518029f1f8
2026-12-02 11:49:15 UTC  CROP  P42 P42_c02.jpg scan_box=1403,1395,1560,1472 size=700x343 on=page.jpg
2026-12-02 11:49:16 UTC  CROP  P43 P43_c02.jpg scan_box=1350,403,1552,494 size=700x315 on=page.jpg
2026-12-02 11:50:31 UTC  CROP  P19 P19_c01.jpg scan_box=97,1174,479,1239 size=700x119 on=G05
2026-12-02 11:51:47 UTC  APPLY  places=17 changed=6 page_sha256=f7349e118f8b4230ff900ab981d8ec7f02dbefc0d75ea5e7e83f03b95945f639 answers_sha256=b2a791777ccab3188e85a079a6236b542b4aaff98f116c17fa2b6450a03b7800 unknown_commands=0
2026-12-02 11:51:47 UTC  DONE  all conditions hold
2026-12-02 12:06:53 UTC  DONE  all conditions hold
```
