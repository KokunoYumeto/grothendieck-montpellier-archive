# How the run worked: Q157x5_21_157-5_109

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_21_157-5_109

Page: cote 157-5, scan 109. Written by tools/done.py from out/progress.log, 2026-12-03 20:14:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| changed, without a close-up | 1 |
| kept, on a close-up | 4 |

Changed without a close-up: P21 (none (G03 x0.72)).

## The log

```
2026-12-03 20:13:23 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=24
2026-12-03 20:13:32 UTC  CROP  P03 P03_c01.jpg scan_box=616,166,1121,301 size=700x187
2026-12-03 20:13:32 UTC  CROP  P03 P03_c02.jpg scan_box=1138,154,1618,298 size=700x210
2026-12-03 20:13:33 UTC  CROP  P04 P04_c01.jpg scan_box=314,295,598,409 size=700x281
2026-12-03 20:13:33 UTC  CROP  P05 P05_c01.jpg scan_box=843,298,1050,404 size=700x358
2026-12-03 20:13:33 UTC  CROP  P07 P07_c01.jpg scan_box=222,392,1059,527 size=700x113
2026-12-03 20:13:33 UTC  CROP  P08 P08_c01.jpg scan_box=609,502,985,641 size=700x259
2026-12-03 20:13:33 UTC  CROP  P08 P08_c02.jpg scan_box=1065,469,1552,612 size=700x206
2026-12-03 20:13:33 UTC  CROP  P10 P10_c01.jpg scan_box=656,830,1187,988 size=700x208
2026-12-03 20:13:33 UTC  CROP  P12 P12_c01.jpg scan_box=607,1161,1128,1302 size=700x189
2026-12-03 20:13:33 UTC  CROP  P18 P18_c01.jpg scan_box=579,1591,1231,1754 size=700x175
2026-12-03 20:13:33 UTC  CROP  P20 P20_c01.jpg scan_box=1041,2080,1224,2186 size=700x405
2026-12-03 20:13:33 UTC  CROP  P22 P22_c01.jpg scan_box=476,2193,940,2308 size=700x173
2026-12-03 20:13:33 UTC  CROP  P23 P23_c01.jpg scan_box=477,2262,830,2348 size=700x171
2026-12-03 20:13:43 UTC  CROP  P06 P06_c01.jpg scan_box=1189,287,1400,432 size=700x481
2026-12-03 20:13:43 UTC  CROP  P16 P16_c01.jpg scan_box=871,1365,1302,1484 size=700x193
2026-12-03 20:13:43 UTC  CROP  P17 P17_c01.jpg scan_box=471,1499,952,1672 size=700x252
2026-12-03 20:13:54 UTC  READINGS  places=10 letters=10 seen_sha256=0362ffc4b0bef5c5c37edcd06cb7ffeef026421ff47f850b631b00610166199a
2026-12-03 20:14:27 UTC  APPLY  places=10 changed=6 page_sha256=6aeb88681c05c6327956fcf617fbad79390df6dbbea3e9e3964c90b3390e6627 answers_sha256=5ab574dcce77e249440d2e0f6131715f5ef0d0cbd4e857eadea7c8b88c54e627 unknown_commands=0
2026-12-03 20:14:27 UTC  DONE  all conditions hold
2026-12-03 20:14:53 UTC  DONE  all conditions hold
```
