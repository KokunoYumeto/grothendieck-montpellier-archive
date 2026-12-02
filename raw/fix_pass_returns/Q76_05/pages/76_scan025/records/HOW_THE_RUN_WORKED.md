# How the run worked: Q76_05_76_025

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q76_05_76_025

Page: cote 76, scan 25. Written by tools/done.py from out/progress.log, 2026-12-02 12:57:32 UTC.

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
| a letter | 6 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 9 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 6 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:19 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=29
2026-12-02 12:20:38 UTC  CROP  P03 P03_c01.jpg scan_box=575,134,833,232 size=700x266
2026-12-02 12:20:38 UTC  CROP  P04 P04_c01.jpg scan_box=880,154,1171,221 size=700x161
2026-12-02 12:20:38 UTC  CROP  P04 P04_c02.jpg scan_box=1152,154,1288,219 size=700x335
2026-12-02 12:20:38 UTC  CROP  P05 P05_c01.jpg scan_box=1303,144,1435,223 size=700x419
2026-12-02 12:20:38 UTC  CROP  P09 P09_c01.jpg scan_box=1374,328,1652,409 size=700x204
2026-12-02 12:20:38 UTC  CROP  P12 P12_c01.jpg scan_box=1289,414,1431,515 size=700x498
2026-12-02 12:20:39 UTC  CROP  P16 P16_c01.jpg scan_box=288,827,673,905 size=700x142
2026-12-02 12:20:39 UTC  CROP  P19 P19_c01.jpg scan_box=1406,1021,1564,1103 size=700x363
2026-12-02 12:20:39 UTC  CROP  P19 P19_c02.jpg scan_box=316,1184,477,1251 size=700x291
2026-12-02 12:20:39 UTC  CROP  P20 P20_c01.jpg scan_box=785,1229,1209,1333 size=700x172
2026-12-02 12:20:39 UTC  CROP  P20 P20_c02.jpg scan_box=1223,1225,1587,1331 size=700x204
2026-12-02 12:20:40 UTC  CROP  P24 P24_c01.jpg scan_box=969,1557,1138,1651 size=700x389
2026-12-02 12:20:40 UTC  CROP  P25 P25_c01.jpg scan_box=704,1644,899,1763 size=700x427
2026-12-02 12:20:40 UTC  CROP  P07 P07_c01.jpg scan_box=1064,227,1473,310 size=700x142 on=G01
2026-12-02 12:21:33 UTC  READINGS  places=11 letters=21 seen_sha256=0264b879e75726a72dc18110d71efd3ba6eef640b6fa9aafc6b6945569f2afb4
2026-12-02 12:23:24 UTC  APPLY  places=11 changed=3 page_sha256=126efb64423aeb710b4f199fe4ce5765ac8fb5e1cbae6d1f0de8b56098382b6f answers_sha256=4515fc6d586c6024afcaf61777c008cde7daad481e67a88440f652281bee66c5 unknown_commands=0
2026-12-02 12:23:24 UTC  DONE  all conditions hold
2026-12-02 12:52:26 UTC  APPLY  places=11 changed=4 page_sha256=598eeee6843e56fd7a055694a85c02913a39fe74fe3dd6886e08ceb13fba7704 answers_sha256=0a81addec5d030273b04bf91919738a1f1765f5a964f7f1f77fc58951f7f0fd6 unknown_commands=0
2026-12-02 12:52:27 UTC  DONE  all conditions hold
2026-12-02 12:57:32 UTC  DONE  all conditions hold
```
