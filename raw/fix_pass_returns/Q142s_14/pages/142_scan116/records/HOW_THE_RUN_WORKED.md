# How the run worked: Q142s_14_142_116

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_14_142_116

Page: cote 142, scan 116. Written by tools/done.py from out/progress.log, 2026-12-02 16:29:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:02:58 UTC  PLACES  places=6 pictures=5 his=0 placed_by_map=26
2026-12-02 16:04:01 UTC  CROP  P01 P01_c01.jpg scan_box=320,36,437,128 size=700x550
2026-12-02 16:04:01 UTC  CROP  P04 P04_c01.jpg scan_box=1356,222,1458,297 size=700x515
2026-12-02 16:04:02 UTC  CROP  P14 P14_c01.jpg scan_box=1479,982,1650,1105 size=700x504
2026-12-02 16:04:02 UTC  CROP  P16 P16_c01.jpg scan_box=1195,1111,1385,1216 size=700x387
2026-12-02 16:04:03 UTC  CROP  P26 P26_c01.jpg scan_box=1137,2128,1608,2245 size=700x174
2026-12-02 16:04:03 UTC  CROP  P27 P27_c01.jpg scan_box=11,1833,275,2072 size=700x634 on=page.jpg
2026-12-02 16:04:04 UTC  CROP  X01 X01_c01.jpg scan_box=794,2095,1007,2162 size=700x220 on=G05
2026-12-02 16:04:04 UTC  CROP  X02 X02_c01.jpg scan_box=712,525,857,612 size=700x420 on=G01
2026-12-02 16:05:11 UTC  CROP  X01 X01_c02.jpg scan_box=272,1815,378,1909 size=700x621 on=G05
2026-12-02 16:05:11 UTC  CROP  P22 P22_c01.jpg scan_box=482,1782,1038,1947 size=700x208 on=G05
2026-12-02 16:24:06 UTC  READINGS  places=6 letters=6 seen_sha256=ce4020c39b45c7008ff765dfe7679672077ebb76955cb62fda3c6b36480cb384
2026-12-02 16:25:10 UTC  CROP  X01 X01_c03.jpg scan_box=887,2095,990,2157 size=700x421 on=G05
2026-12-02 16:29:05 UTC  APPLY  places=6 changed=5 page_sha256=e1e0fc25686f1903cf94bbc37e51b4f0afd52a1f96210ce2825bf157f1300cdf answers_sha256=83a734db22cb7e61745117eedb3918eaefec032e1e43fdd989cd2fa8277e53a1 unknown_commands=0
2026-12-02 16:29:06 UTC  DONE  all conditions hold
2026-12-02 16:29:55 UTC  DONE  all conditions hold
```
