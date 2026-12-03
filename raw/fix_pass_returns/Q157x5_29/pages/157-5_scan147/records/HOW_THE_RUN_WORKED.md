# How the run worked: Q157x5_29_157-5_147

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_29_157-5_147

Page: cote 157-5, scan 147. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:57 UTC.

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
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:51 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=13
2026-12-03 15:41:33 UTC  CROP  P01 P01_c01.jpg scan_box=450,170,566,249 size=700x477
2026-12-03 15:41:33 UTC  CROP  P02 P02_c01.jpg scan_box=1443,294,1624,395 size=700x391
2026-12-03 15:41:33 UTC  CROP  P02 P02_c02.jpg scan_box=251,432,628,537 size=700x195
2026-12-03 15:41:34 UTC  CROP  P03 P03_c01.jpg scan_box=1081,399,1253,490 size=700x370
2026-12-03 15:41:34 UTC  CROP  P04 P04_c01.jpg scan_box=841,674,929,779 size=587x700
2026-12-03 15:41:34 UTC  CROP  P05 P05_c01.jpg scan_box=246,1109,433,1185 size=700x284
2026-12-03 15:41:34 UTC  CROP  P06 P06_c01.jpg scan_box=592,1461,855,1599 size=700x367
2026-12-03 15:41:35 UTC  CROP  P07 P07_c01.jpg scan_box=779,1824,886,1905 size=700x530
2026-12-03 15:41:35 UTC  CROP  P08 P08_c01.jpg scan_box=1042,1781,1157,1891 size=700x670
2026-12-03 15:41:35 UTC  CROP  P10 P10_c01.jpg scan_box=551,2021,690,2095 size=700x373
2026-12-03 15:41:35 UTC  CROP  P11 P11_c01.jpg scan_box=1079,2042,1272,2148 size=700x384
2026-12-03 15:41:36 UTC  CROP  P12 P12_c01.jpg scan_box=1386,2094,1574,2199 size=700x391
2026-12-03 15:41:36 UTC  CROP  P13 P13_c01.jpg scan_box=485,2258,813,2349 size=700x194
2026-12-03 15:41:36 UTC  CROP  P13 P13_c02.jpg scan_box=870,2217,1229,2334 size=700x228
2026-12-03 15:42:25 UTC  CROP  P13 P13_c03.jpg scan_box=1152,2196,1666,2315 size=700x162
2026-12-03 15:42:52 UTC  READINGS  places=12 letters=12 seen_sha256=3398c450385d8a098473cdde47b5151eb279029518e29551a58351d003b08be9
2026-12-03 15:43:43 UTC  CROP  X01 X01_c01.jpg scan_box=244,930,348,998 size=700x458 on=G02
2026-12-03 15:44:32 UTC  APPLY  places=12 changed=11 page_sha256=f0d7a4f3ddece9e161a6fa5762fc3ee7cb5f95dc10b438cfea26df5df9c27d08 answers_sha256=06475bdc3d4c041830022f71aef0a945c2e94fc7f2f3c1bbcfe34a3d634c98f7 unknown_commands=0
2026-12-03 15:44:32 UTC  DONE  all conditions hold
2026-12-03 16:04:57 UTC  DONE  all conditions hold
```
