# How the run worked: Q157x5_40_157-5_201

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_40_157-5_201

Page: cote 157-5, scan 201. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:52:39 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=19
2026-12-03 15:53:10 UTC  CROP  P05 P05_c01.jpg scan_box=482,1171,686,1280 size=700x374
2026-12-03 15:53:11 UTC  CROP  P07 P07_c01.jpg scan_box=703,1255,816,1324 size=700x427
2026-12-03 15:53:11 UTC  CROP  P10 P10_c01.jpg scan_box=1172,1319,1303,1401 size=700x438
2026-12-03 15:53:11 UTC  CROP  P11 P11_c01.jpg scan_box=1115,1531,1210,1606 size=700x553
2026-12-03 15:53:11 UTC  CROP  P12 P12_c01.jpg scan_box=294,1707,752,1832 size=700x191
2026-12-03 15:53:12 UTC  CROP  P17 P17_c01.jpg scan_box=1374,2096,1578,2172 size=700x261
2026-12-03 15:53:12 UTC  CROP  P20 P20_c01.jpg scan_box=43,2092,306,2340 size=700x660
2026-12-03 15:53:50 UTC  CROP  P20 P20_c02.jpg scan_box=0,2056,423,2340 size=700x470 on=page.jpg
2026-12-03 15:54:01 UTC  READINGS  places=7 letters=7 seen_sha256=2d0d5d9aa98c1b7ed6e3217a257252de947349df59f4fc833882a64a5a4b708c
2026-12-03 15:55:09 UTC  CROP  X01 X01_c01.jpg scan_box=750,1674,1115,1790 size=700x222 on=G03
2026-12-03 15:56:00 UTC  APPLY  places=7 changed=7 page_sha256=ccbf4674abddea7e6813829e7418bfb944fe818f99d9c04f0184d6a28a494fe9 answers_sha256=22dbb5f825ec06a3443ffa2fc1cf284daba20957d5cbe6bc82b2e01ea9acdbb0 unknown_commands=0
2026-12-03 15:56:00 UTC  DONE  all conditions hold
```
