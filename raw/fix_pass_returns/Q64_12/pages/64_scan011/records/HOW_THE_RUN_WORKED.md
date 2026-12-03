# How the run worked: Q64_12_64_011

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_12_64_011

Page: cote 64, scan 11. Written by tools/done.py from out/progress.log, 2026-12-03 12:55:24 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 9 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 13 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 4 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 12:30:38 UTC  PLACES  places=19 pictures=7 his=0 placed_by_map=24
2026-12-03 12:40:43 UTC  CROP  P01 P01_c01.jpg scan_box=1172,51,1293,190 size=609x700
2026-12-03 12:40:44 UTC  CROP  P01 P01_c02.jpg scan_box=913,65,1062,175 size=700x517
2026-12-03 12:40:44 UTC  CROP  P02 P02_c01.jpg scan_box=1085,172,1283,246 size=700x262
2026-12-03 12:40:44 UTC  CROP  P03 P03_c01.jpg scan_box=671,284,796,364 size=700x448
2026-12-03 12:40:44 UTC  CROP  P04 P04_c01.jpg scan_box=1233,376,1459,438 size=700x192
2026-12-03 12:40:44 UTC  CROP  P04 P04_c02.jpg scan_box=1259,436,1452,487 size=700x185
2026-12-03 12:40:45 UTC  CROP  P04 P04_c03.jpg scan_box=1247,486,1480,557 size=700x213
2026-12-03 12:40:45 UTC  CROP  P05 P05_c01.jpg scan_box=783,597,1184,684 size=700x152
2026-12-03 12:40:45 UTC  CROP  P06 P06_c01.jpg scan_box=1347,669,1606,746 size=700x208
2026-12-03 12:40:45 UTC  CROP  P06 P06_c02.jpg scan_box=290,769,673,845 size=700x139
2026-12-03 12:40:45 UTC  CROP  P08 P08_c01.jpg scan_box=731,1023,990,1096 size=700x197
2026-12-03 12:40:45 UTC  CROP  P11 P11_c01.jpg scan_box=507,1311,662,1389 size=700x352
2026-12-03 12:40:46 UTC  CROP  P12 P12_c01.jpg scan_box=1109,1258,1214,1335 size=700x513
2026-12-03 12:40:46 UTC  CROP  P13 P13_c01.jpg scan_box=502,1430,1171,1528 size=700x103
2026-12-03 12:40:46 UTC  CROP  P13 P13_c02.jpg scan_box=550,1499,1220,1571 size=700x75
2026-12-03 12:40:46 UTC  CROP  P14 P14_c01.jpg scan_box=1017,1595,1327,1687 size=700x208
2026-12-03 12:40:46 UTC  CROP  P17 P17_c01.jpg scan_box=846,1767,1000,1852 size=700x386
2026-12-03 12:40:46 UTC  CROP  P18 P18_c01.jpg scan_box=280,1833,606,1960 size=700x273
2026-12-03 12:40:47 UTC  CROP  P19 P19_c01.jpg scan_box=375,1865,806,1961 size=700x156
2026-12-03 12:40:47 UTC  CROP  P24 P24_c01.jpg scan_box=565,2217,955,2314 size=700x174
2026-12-03 12:40:47 UTC  CROP  P25 P25_c01.jpg scan_box=65,1003,487,1289 size=700x474
2026-12-03 12:40:47 UTC  CROP  P25 P25_c02.jpg scan_box=18,1205,445,1466 size=700x428
2026-12-03 12:40:47 UTC  CROP  P26 P26_c01.jpg scan_box=27,1327,471,1674 size=700x547
2026-12-03 12:40:47 UTC  CROP  P26 P26_c02.jpg scan_box=5,1510,326,1778 size=700x584
2026-12-03 12:43:38 UTC  READINGS  places=19 letters=35 seen_sha256=488fb9043d588df65cb2eb1d28ac3c2ff021023f4e5375f0291a0b0212801f0d
2026-12-03 12:46:04 UTC  CROP  P26 P26_c03.jpg scan_box=274,2226,349,2324 size=536x700 on=G06
2026-12-03 12:49:54 UTC  CROP  X01 X01_c01.jpg scan_box=1112,893,1259,963 size=700x333 on=G03
2026-12-03 12:54:40 UTC  APPLY  places=19 changed=13 page_sha256=97b91a34512fe818d9e957205325dc6e6948a8b04ff6afafc78f221215106672 answers_sha256=5beceb244652c9ae110bf911bd18d930ea250c1188a8f179721099ae87d2234e unknown_commands=0
2026-12-03 12:54:40 UTC  DONE  all conditions hold
2026-12-03 12:55:24 UTC  DONE  all conditions hold
```
