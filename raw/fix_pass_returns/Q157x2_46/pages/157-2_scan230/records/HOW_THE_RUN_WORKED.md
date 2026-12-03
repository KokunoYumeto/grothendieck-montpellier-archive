# How the run worked: Q157x2_46_157-2_230

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_46_157-2_230

Page: cote 157-2, scan 230. Written by tools/done.py from out/progress.log, 2026-12-03 17:10:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |

Changed without a close-up: none.

## The log

```
2026-12-03 17:05:32 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=24
2026-12-03 17:06:33 UTC  CROP  P01 P01_c01.jpg scan_box=418,111,580,173 size=700x268
2026-12-03 17:06:33 UTC  CROP  P02 P02_c01.jpg scan_box=1497,94,1677,195 size=700x393
2026-12-03 17:06:34 UTC  CROP  P05 P05_c01.jpg scan_box=576,346,801,418 size=700x224
2026-12-03 17:06:34 UTC  CROP  P12 P12_c01.jpg scan_box=501,1143,746,1200 size=700x163
2026-12-03 17:06:34 UTC  CROP  P13 P13_c01.jpg scan_box=234,1199,532,1309 size=700x258
2026-12-03 17:06:34 UTC  CROP  P18 P18_c01.jpg scan_box=782,1468,1260,1556 size=700x129
2026-12-03 17:06:34 UTC  CROP  P18 P18_c02.jpg scan_box=1240,1437,1644,1538 size=700x175
2026-12-03 17:06:35 UTC  CROP  P18 P18_c03.jpg scan_box=1541,1457,1648,1523 size=700x432
2026-12-03 17:06:35 UTC  CROP  P21 P21_c01.jpg scan_box=553,1693,770,1768 size=700x242
2026-12-03 17:06:35 UTC  CROP  P21 P21_c02.jpg scan_box=923,1695,1278,1770 size=700x148
2026-12-03 17:06:35 UTC  CROP  P23 P23_c01.jpg scan_box=871,2135,1002,2218 size=700x444
2026-12-03 17:06:36 UTC  CROP  P23 P23_c02.jpg scan_box=1125,2128,1230,2239 size=662x700
2026-12-03 17:07:58 UTC  READINGS  places=8 letters=8 seen_sha256=923cb152745e3404a38c803bc0eaab512115d0dc88b22f372b55eb8fa3e21adb
2026-12-03 17:08:49 UTC  CROP  X01 X01_c01.jpg scan_box=1267,1502,1541,1580 size=700x199 on=G04
2026-12-03 17:10:45 UTC  APPLY  places=8 changed=9 page_sha256=34d358b13c5d50a8b1c38db162c7d752c2afa560c6edcce23b4556567857b09f answers_sha256=5c466dc069b74afe72476ecb07e6da86e95e495ee6c1a1421e4f0c3e9f29a783 unknown_commands=0
2026-12-03 17:10:45 UTC  DONE  all conditions hold
```
