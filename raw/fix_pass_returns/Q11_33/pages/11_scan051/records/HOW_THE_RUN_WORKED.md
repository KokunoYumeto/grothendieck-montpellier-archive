# How the run worked: Q11_33_11_051

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q11_33_11_051

Page: cote 11, scan 51. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 8 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 5 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 10 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 2 |

Changed without a close-up: X01 (none (G01 x1.00)).

## The log

```
2026-12-02 12:41:33 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=14
2026-12-02 12:42:49 UTC  CROP  P01 P01_c01.jpg scan_box=233,46,653,135 size=700x148
2026-12-02 12:42:49 UTC  CROP  P03 P03_c01.jpg scan_box=70,165,287,260 size=700x306 on=page.jpg
2026-12-02 12:42:49 UTC  CROP  P03 P03_c02.jpg scan_box=547,175,659,229 size=700x338
2026-12-02 12:42:49 UTC  CROP  P04 P04_c01.jpg scan_box=431,263,600,335 size=700x298
2026-12-02 12:42:49 UTC  CROP  P05 P05_c01.jpg scan_box=435,331,506,387 size=700x552
2026-12-02 12:42:50 UTC  CROP  P06 P06_c01.jpg scan_box=465,449,703,518 size=700x203
2026-12-02 12:42:50 UTC  CROP  P07 P07_c01.jpg scan_box=78,532,356,621 size=700x224
2026-12-02 12:42:50 UTC  CROP  P08 P08_c01.jpg scan_box=519,614,751,680 size=700x199
2026-12-02 12:42:50 UTC  CROP  P08 P08_c02.jpg scan_box=953,586,1282,658 size=700x153
2026-12-02 12:42:51 UTC  CROP  P09 P09_c01.jpg scan_box=513,691,731,758 size=700x215
2026-12-02 12:42:51 UTC  CROP  P09 P09_c02.jpg scan_box=1056,668,1259,743 size=700x259
2026-12-02 12:42:51 UTC  CROP  P10 P10_c01.jpg scan_box=699,910,861,981 size=700x307
2026-12-02 12:42:51 UTC  CROP  P11 P11_c01.jpg scan_box=76,1009,451,1098 size=700x166
2026-12-02 12:42:51 UTC  CROP  P12 P12_c01.jpg scan_box=556,1076,751,1215 size=700x499
2026-12-02 12:42:52 UTC  CROP  P12 P12_c02.jpg scan_box=786,1069,1168,1135 size=700x121
2026-12-02 12:42:52 UTC  CROP  P13 P13_c01.jpg scan_box=746,1333,905,1437 size=700x458
2026-12-02 12:42:52 UTC  CROP  P13 P13_c02.jpg scan_box=588,1241,887,1365 size=700x290
2026-12-02 12:42:52 UTC  CROP  P13 P13_c03.jpg scan_box=591,1399,969,1558 size=700x294
2026-12-02 12:42:52 UTC  CROP  P14 P14_c01.jpg scan_box=789,1712,1051,1775 size=700x168
2026-12-02 12:42:53 UTC  CROP  P14 P14_c02.jpg scan_box=1058,1682,1421,1764 size=700x158
2026-12-02 12:44:03 UTC  READINGS  places=13 letters=22 seen_sha256=09301716f9386fe9ab753f88c3426af2852c4cb79f9f9e03cbf1f7854e1ea0fa
2026-12-02 12:47:06 UTC  APPLY  places=13 changed=12 page_sha256=e7120334b87c88e82ab9d55964e2fc68b02abb26c8b8126e63077ee0816230ed answers_sha256=9e3f6e20dc9df9c0e3300549e7c440ef3888b99a8c0e8bfc281adaec59e1be99 unknown_commands=9
2026-12-02 12:47:06 UTC  DONE  all conditions hold
2026-12-02 12:47:54 UTC  APPLY  places=13 changed=12 page_sha256=54488a69c75b948ebfedfe49649125eec9236e1653512f57d712598e819db9b2 answers_sha256=bb8c46813fd2ec24c85c53d3498fd9c49b2cb77b319eaad63b9b6dde39ce4771 unknown_commands=0
2026-12-02 12:47:54 UTC  DONE  all conditions hold
2026-12-02 12:53:04 UTC  APPLY  places=13 changed=12 page_sha256=54488a69c75b948ebfedfe49649125eec9236e1653512f57d712598e819db9b2 answers_sha256=148438c9d7401bdf9705d280ed9838cb6b5cbc8ac9cae2fbc2b2ff43b95c9dd0 unknown_commands=0
2026-12-02 12:53:04 UTC  DONE  all conditions hold
2026-12-02 12:56:00 UTC  DONE  all conditions hold
```
