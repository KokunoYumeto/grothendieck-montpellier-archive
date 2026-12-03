# How the run worked: Q157x4_26_157-4_130

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_26_157-4_130

Page: cote 157-4, scan 130. Written by tools/done.py from out/progress.log, 2026-12-03 15:57:42 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:06 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=18
2026-12-03 15:52:56 UTC  CROP  P01 P01_c01.jpg scan_box=468,100,592,166 size=700x373
2026-12-03 15:52:56 UTC  CROP  P03 P03_c01.jpg scan_box=992,166,1182,249 size=700x306
2026-12-03 15:52:56 UTC  CROP  P08 P08_c01.jpg scan_box=405,705,518,892 size=423x700
2026-12-03 15:52:57 UTC  CROP  P09 P09_c01.jpg scan_box=236,981,466,1044 size=700x192
2026-12-03 15:52:57 UTC  CROP  P10 P10_c01.jpg scan_box=579,937,1049,1016 size=700x118
2026-12-03 15:52:57 UTC  CROP  P11 P11_c01.jpg scan_box=957,1018,1113,1128 size=700x494
2026-12-03 15:52:57 UTC  CROP  P12 P12_c01.jpg scan_box=1074,1550,1406,1687 size=700x289
2026-12-03 15:52:57 UTC  CROP  P12 P12_c02.jpg scan_box=702,1501,1172,1626 size=700x186
2026-12-03 15:52:58 UTC  CROP  P18 P18_c01.jpg scan_box=1584,2266,1662,2335 size=700x619
2026-12-03 15:54:30 UTC  READINGS  places=8 letters=8 seen_sha256=181f097e6a947cf3e0e675744a7511edb1c6d66345ff0e2fca62c0f3e8f7601c
2026-12-03 15:55:40 UTC  CROP  P12 P12_c03.jpg scan_box=697,1588,918,1689 size=700x320
2026-12-03 15:57:42 UTC  APPLY  places=8 changed=5 page_sha256=d9529899d38efdac620e3f5468939a73aaac0f0175b9cd0a47bea6151e21113b answers_sha256=36640f887b41be2920b35b8a94311fd34d93d5a74629f09ae0d7565ac6068da4 unknown_commands=0
2026-12-03 15:57:42 UTC  DONE  all conditions hold
```
