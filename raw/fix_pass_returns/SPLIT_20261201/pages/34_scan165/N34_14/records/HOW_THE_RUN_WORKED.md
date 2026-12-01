# How the run worked: N34_14_34_165

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_14_34_165

Page: cote 34, scan 165. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 5 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 4 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## The log

```
2026-12-01 18:00:58 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=11
2026-12-01 18:01:45 UTC  CROP  P01 P01_c01.jpg scan_box=387,82,855,157 size=700x112
2026-12-01 18:01:46 UTC  CROP  P02 P02_c01.jpg scan_box=1283,88,1420,160 size=700x368
2026-12-01 18:01:46 UTC  CROP  P03 P03_c01.jpg scan_box=547,234,846,311 size=700x180
2026-12-01 18:01:46 UTC  CROP  P03 P03_c02.jpg scan_box=959,229,1280,317 size=700x192
2026-12-01 18:01:46 UTC  CROP  P05 P05_c01.jpg scan_box=1107,405,1203,497 size=700x671
2026-12-01 18:01:47 UTC  CROP  P10 P10_c01.jpg scan_box=206,912,490,992 size=700x197
2026-12-01 18:01:47 UTC  CROP  P10 P10_c02.jpg scan_box=484,904,746,996 size=700x246
2026-12-01 18:01:47 UTC  CROP  P10 P10_c03.jpg scan_box=975,894,1506,1033 size=700x183
2026-12-01 18:01:47 UTC  CROP  P11 P11_c01.jpg scan_box=816,1167,1279,1259 size=700x139
2026-12-01 18:01:48 UTC  CROP  P18 P18_c01.jpg scan_box=252,1592,366,1667 size=700x461
2026-12-01 18:01:48 UTC  CROP  P19 P19_c01.jpg scan_box=243,1679,369,1757 size=700x433
2026-12-01 18:01:48 UTC  CROP  P19 P19_c02.jpg scan_box=576,1645,862,1755 size=700x269
2026-12-01 18:01:48 UTC  CROP  P19 P19_c03.jpg scan_box=950,1646,1173,1747 size=700x317
2026-12-01 18:01:49 UTC  CROP  P20 P20_c01.jpg scan_box=614,1865,1095,1949 size=700x122
2026-12-01 18:01:49 UTC  CROP  P20 P20_c02.jpg scan_box=1030,1834,1362,1958 size=700x261
2026-12-01 18:02:27 UTC  CROP  P10 P10_c04.jpg scan_box=769,909,991,1003 size=700x296
2026-12-01 18:02:59 UTC  READINGS  places=9 letters=17 seen_sha256=caaef04efd81b9588f4ce2426a5823ac3f6e03160b5c2d7f619c26aba5042e9d
2026-12-01 18:04:29 UTC  APPLY  places=9 changed=7 page_sha256=2f4c743c6886b541de3ef6f72c146f9eafddc787a260e419dd31568ccd594cb1 answers_sha256=5b027f38ce80e97d851bb11976afb6a4674d054a33db4f38a4e4b7b2fa9038e4 unknown_commands=0
2026-12-01 18:04:29 UTC  DONE  all conditions hold
2026-12-01 18:06:59 UTC  DONE  all conditions hold
2026-12-01 18:08:25 UTC  DONE  all conditions hold
```
