# How the run worked: Q64_15_64_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_15_64_024

Page: cote 64, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 15:37:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:08:02 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=17
2026-12-03 15:09:21 UTC  CROP  P03 P03_c01.jpg scan_box=536,260,803,353 size=700x244
2026-12-03 15:09:22 UTC  CROP  P04 P04_c01.jpg scan_box=1308,315,1443,422 size=700x555
2026-12-03 15:09:22 UTC  CROP  P05 P05_c01.jpg scan_box=438,436,719,538 size=700x254
2026-12-03 15:09:22 UTC  CROP  P06 P06_c01.jpg scan_box=999,439,1629,569 size=700x144
2026-12-03 15:09:22 UTC  CROP  P07 P07_c01.jpg scan_box=390,570,1105,700 size=700x127
2026-12-03 15:09:23 UTC  CROP  P10 P10_c01.jpg scan_box=267,1043,365,1107 size=700x457
2026-12-03 15:09:23 UTC  CROP  P11 P11_c01.jpg scan_box=441,979,993,1088 size=700x138
2026-12-03 15:09:23 UTC  CROP  P12 P12_c01.jpg scan_box=490,1107,761,1308 size=700x519
2026-12-03 15:09:23 UTC  CROP  P12 P12_c02.jpg scan_box=755,1086,983,1191 size=700x322
2026-12-03 15:09:23 UTC  CROP  P12 P12_c03.jpg scan_box=859,1169,1349,1323 size=700x220
2026-12-03 15:09:24 UTC  CROP  P12 P12_c04.jpg scan_box=911,1281,1467,1387 size=700x133
2026-12-03 15:09:24 UTC  CROP  P13 P13_c01.jpg scan_box=557,1583,937,1686 size=700x190 on=G05
2026-12-03 15:09:24 UTC  CROP  P13 P13_c02.jpg scan_box=603,1673,932,1781 size=700x230
2026-12-03 15:09:24 UTC  CROP  P13 P13_c03.jpg scan_box=1153,1624,1495,1728 size=700x213
2026-12-03 15:09:24 UTC  CROP  P14 P14_c01.jpg scan_box=663,1747,841,1807 size=700x236
2026-12-03 15:09:25 UTC  CROP  P15 P15_c01.jpg scan_box=555,1844,941,1996 size=700x276
2026-12-03 15:09:25 UTC  CROP  P15 P15_c02.jpg scan_box=602,1998,811,2131 size=700x445
2026-12-03 15:09:25 UTC  CROP  P17 P17_c01.jpg scan_box=498,2198,878,2296 size=700x181
2026-12-03 15:09:25 UTC  CROP  P17 P17_c02.jpg scan_box=439,2278,937,2349 size=700x100
2026-12-03 15:10:57 UTC  READINGS  places=13 letters=26 seen_sha256=db60f3d03de939c2154e58607a3f74ba9f20eb2fb840f0e7407471fb31c60e6d
2026-12-03 15:14:50 UTC  APPLY  places=13 changed=10 page_sha256=5b02e589f0e66b77d50688781e331f5fcefe1ab9865b91ca7b31b552252c58ba answers_sha256=9ab19b797d5300f036b1f149f0bce3c4a20ef9c65c88a2cdb89225bff78a9772 unknown_commands=0
2026-12-03 15:14:51 UTC  DONE  all conditions hold
2026-12-03 15:37:00 UTC  DONE  all conditions hold
```
