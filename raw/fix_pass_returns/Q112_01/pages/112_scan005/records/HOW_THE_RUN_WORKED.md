# How the run worked: Q112_01_112_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q112_01_112_005

Page: cote 112, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 2 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:42:36 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=22
2026-12-02 12:44:12 UTC  CROP  P04 P04_c01.jpg scan_box=1768,721,2189,815 size=700x156
2026-12-02 12:44:12 UTC  CROP  P09 P09_c01.jpg scan_box=2001,1183,2328,1261 size=700x167
2026-12-02 12:44:12 UTC  CROP  P12 P12_c01.jpg scan_box=1904,466,2359,635 size=700x260 on=G01
2026-12-02 12:44:12 UTC  CROP  P12 P12_c02.jpg scan_box=2399,498,2704,620 size=700x280 on=G01
2026-12-02 12:44:13 UTC  CROP  P12 P12_c03.jpg scan_box=2406,613,3003,880 size=700x313 on=G02
2026-12-02 12:44:13 UTC  CROP  P15 P15_c01.jpg scan_box=550,1298,1088,1651 size=700x459
2026-12-02 12:44:13 UTC  CROP  P16 P16_c01.jpg scan_box=2125,1290,2479,1424 size=700x265 on=G03
2026-12-02 12:44:13 UTC  CROP  P17 P17_c01.jpg scan_box=1950,1435,2338,1616 size=700x327
2026-12-02 12:44:14 UTC  CROP  P17 P17_c02.jpg scan_box=2440,1460,2721,1633 size=700x431
2026-12-02 12:44:14 UTC  CROP  P22 P22_c01.jpg scan_box=1789,1997,2418,2179 size=700x203
2026-12-02 12:44:14 UTC  CROP  P22 P22_c02.jpg scan_box=2372,1976,2946,2118 size=700x173
2026-12-02 12:44:14 UTC  CROP  P10 P10_c01.jpg scan_box=2029,124,2673,384 size=700x283 on=page.jpg
2026-12-02 12:45:41 UTC  CROP  X01 X01_c01.jpg scan_box=1724,1636,2459,1949 size=700x298 on=G04
2026-12-02 12:45:41 UTC  CROP  X02 X02_c01.jpg scan_box=688,1616,1206,1770 size=700x208 on=G04
2026-12-02 12:47:32 UTC  READINGS  places=7 letters=7 seen_sha256=a0582c576b794f90826494a57b99c78e98a383536e34a3f9f4ef8b79ed6f932f
2026-12-02 13:00:50 UTC  CROP  X03 X03_c01.jpg scan_box=852,1933,1067,2118 size=700x602 on=G04
2026-12-02 13:05:11 UTC  CROP-REFUSED  P04 used=15 cap=14
2026-12-02 13:05:12 UTC  CROP-REFUSED  P09 used=15 cap=14
2026-12-02 13:05:30 UTC  CROP  P11 P11_c01.jpg scan_box=2553,228,2902,379 size=700x303 on=page.jpg
2026-12-02 13:05:30 UTC  CROP  P18 P18_c01.jpg scan_box=243,1598,540,1848 size=700x589 on=page.jpg
2026-12-02 13:05:30 UTC  CROP  P21 P21_c01.jpg scan_box=466,1969,861,2101 size=700x234 on=G04
2026-12-02 13:07:37 UTC  APPLY  places=7 changed=10 page_sha256=61fe68ce9d03dd0793eb1071b7f754ab9d395f6b378e7c96a8470d93d2cef4aa answers_sha256=d76723be64e36022a3a9597e8b8f940c0da5216a076a7c041deea05ea99e9d5a unknown_commands=0
2026-12-02 13:07:37 UTC  DONE  all conditions hold
2026-12-02 13:09:28 UTC  DONE  all conditions hold
```
