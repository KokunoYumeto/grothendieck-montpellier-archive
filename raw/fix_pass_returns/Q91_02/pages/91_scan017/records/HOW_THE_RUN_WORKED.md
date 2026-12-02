# How the run worked: Q91_02_91_017

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_02_91_017

Page: cote 91, scan 17. Written by tools/done.py from out/progress.log, 2026-12-02 13:08:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 4 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 12 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:25:01 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=26
2026-12-02 12:32:17 UTC  CROP  P04 P04_c01.jpg scan_box=773,438,873,493 size=700x385
2026-12-02 12:32:17 UTC  CROP  P05 P05_c01.jpg scan_box=1221,430,1427,487 size=700x194
2026-12-02 12:32:18 UTC  CROP  P06 P06_c01.jpg scan_box=386,525,557,587 size=700x254
2026-12-02 12:32:18 UTC  CROP  P08 P08_c01.jpg scan_box=312,617,416,694 size=700x518
2026-12-02 12:32:18 UTC  CROP  P08 P08_c02.jpg scan_box=415,616,818,695 size=700x137
2026-12-02 12:32:18 UTC  CROP  P09 P09_c01.jpg scan_box=864,599,1231,677 size=700x149
2026-12-02 12:32:18 UTC  CROP  P12 P12_c01.jpg scan_box=723,837,1180,934 size=700x149
2026-12-02 12:32:18 UTC  CROP  P13 P13_c01.jpg scan_box=711,769,1281,846 size=700x95 on=G02
2026-12-02 12:32:19 UTC  CROP  P16 P16_c01.jpg scan_box=426,1289,918,1389 size=700x142
2026-12-02 12:32:19 UTC  CROP  P21 P21_c01.jpg scan_box=547,1780,624,1833 size=700x482
2026-12-02 12:32:19 UTC  CROP  P22 P22_c01.jpg scan_box=949,1738,1294,1817 size=700x160
2026-12-02 12:32:19 UTC  CROP  P23 P23_c01.jpg scan_box=1327,1725,1615,1806 size=700x197
2026-12-02 12:32:19 UTC  CROP  P26 P26_c01.jpg scan_box=1242,1976,1375,2052 size=700x400
2026-12-02 12:32:20 UTC  CROP  P27 P27_c01.jpg scan_box=1391,1984,1674,2077 size=700x230
2026-12-02 12:32:20 UTC  CROP  P28 P28_c01.jpg scan_box=27,1639,356,1974 size=687x700 on=G04
2026-12-02 12:41:04 UTC  CROP  P28 P28_c02.jpg scan_box=31,1779,293,1886 size=700x286 on=G04
2026-12-02 12:41:39 UTC  READINGS  places=14 letters=28 seen_sha256=7a3696b4378e94e40341820d5a70de1c2b6e632053ff80db2806ccd2c58a428a
2026-12-02 12:53:16 UTC  APPLY  places=14 changed=5 page_sha256=169f47df4c1c3f6f69ca30253066ba4c469a4a25fe6130e7c2e17556beb07502 answers_sha256=3cfdcf5afcbaf35bd8439b556219f92f474d236a76ad38e25d69a6d01917624d unknown_commands=0
2026-12-02 12:53:16 UTC  DONE  all conditions hold
2026-12-02 13:08:46 UTC  DONE  all conditions hold
```
