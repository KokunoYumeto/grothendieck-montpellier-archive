# How the run worked: Q157x3_28_157-3_138

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_28_157-3_138

Page: cote 157-3, scan 138. Written by tools/done.py from out/progress.log, 2026-12-03 20:44:38 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:40:40 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=27
2026-12-03 20:40:49 UTC  CROP  P02 P02_c01.jpg scan_box=1003,71,1481,174 size=700x151
2026-12-03 20:40:49 UTC  CROP  P04 P04_c01.jpg scan_box=1205,150,1418,263 size=700x371
2026-12-03 20:40:50 UTC  CROP  P07 P07_c01.jpg scan_box=1355,399,1607,503 size=700x289
2026-12-03 20:40:50 UTC  CROP  P10 P10_c01.jpg scan_box=576,735,863,851 size=700x283
2026-12-03 20:40:50 UTC  CROP  P11 P11_c01.jpg scan_box=1219,685,1518,785 size=700x234
2026-12-03 20:40:50 UTC  CROP  P12 P12_c01.jpg scan_box=293,838,464,941 size=700x422
2026-12-03 20:40:50 UTC  CROP  P17 P17_c01.jpg scan_box=1143,901,1383,999 size=700x286
2026-12-03 20:40:50 UTC  CROP  P22 P22_c01.jpg scan_box=1314,1585,1525,1661 size=700x252
2026-12-03 20:40:50 UTC  CROP  P23 P23_c01.jpg scan_box=597,1783,945,1988 size=700x412
2026-12-03 20:40:50 UTC  CROP  P23 P23_c02.jpg scan_box=852,1783,1221,2024 size=700x457
2026-12-03 20:40:50 UTC  CROP  P23 P23_c03.jpg scan_box=623,1949,1022,2057 size=700x189
2026-12-03 20:40:50 UTC  CROP  P23 P23_c04.jpg scan_box=231,1900,339,2012 size=675x700
2026-12-03 20:40:50 UTC  CROP  P24 P24_c01.jpg scan_box=213,2055,799,2210 size=700x185
2026-12-03 20:40:50 UTC  CROP  P26 P26_c01.jpg scan_box=1348,2112,1557,2219 size=700x358
2026-12-03 20:40:50 UTC  CROP  P27 P27_c01.jpg scan_box=728,2268,1446,2354 size=700x84
2026-12-03 20:41:09 UTC  READINGS  places=12 letters=12 seen_sha256=1ab7be3836dd10ac6f47dacd2f26e578d8150cdeb517ee08337eb25b1df5b74a
2026-12-03 20:41:15 UTC  CROP  X01 X01_c01.jpg scan_box=854,2131,1290,2267 size=700x218 on=G05
2026-12-03 20:41:49 UTC  APPLY  places=12 changed=8 page_sha256=f431bd8fe11469b1a3c05337cdcb337dcd198a2df8d48ca3c794d8d88fb27466 answers_sha256=80b518f30245c928130b97fb6a0e5e0680a63a4828afe0e27154bd2716f160f5 unknown_commands=0
2026-12-03 20:41:49 UTC  DONE  all conditions hold
2026-12-03 20:44:38 UTC  DONE  all conditions hold
```
