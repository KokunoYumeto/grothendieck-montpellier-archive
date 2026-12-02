# How the run worked: P79_08_79_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run P79_08_79_162

Page: cote 79, scan 162. Written by tools/done.py from out/progress.log, 2026-12-02 08:32:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 20 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 24 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

20 places listed.

| by choice | places |
|---|---|
| a letter | 10 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 6 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 15 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 7 |
| kept, without a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:10:54 UTC  PLACES  places=20 pictures=5 his=0 placed_by_map=19
2026-12-02 08:12:59 UTC  CROP  P01 P01_c01.jpg scan_box=390,37,937,170 size=700x170
2026-12-02 08:12:59 UTC  CROP  P02 P02_c01.jpg scan_box=652,167,897,309 size=700x406
2026-12-02 08:13:00 UTC  CROP  P02 P02_c02.jpg scan_box=1165,369,1559,475 size=700x188 on=G02
2026-12-02 08:13:00 UTC  CROP  P03 P03_c01.jpg scan_box=604,495,756,570 size=700x345 on=G02
2026-12-02 08:13:00 UTC  CROP  P04 P04_c01.jpg scan_box=698,660,823,771 size=700x622
2026-12-02 08:13:00 UTC  CROP  P04 P04_c02.jpg scan_box=1153,563,1462,748 size=700x419
2026-12-02 08:13:00 UTC  CROP  P04 P04_c03.jpg scan_box=1105,793,1283,888 size=700x374
2026-12-02 08:13:00 UTC  CROP  P05 P05_c01.jpg scan_box=817,988,1120,1102 size=700x263
2026-12-02 08:13:01 UTC  CROP  P05 P05_c02.jpg scan_box=960,1095,1273,1205 size=700x246
2026-12-02 08:13:01 UTC  CROP  P07 P07_c01.jpg scan_box=231,1265,623,1521 size=700x457 on=page.jpg
2026-12-02 08:13:01 UTC  CROP  P08 P08_c01.jpg scan_box=1235,1305,1570,1444 size=700x290
2026-12-02 08:13:01 UTC  CROP  P09 P09_c01.jpg scan_box=533,1529,682,1635 size=700x498
2026-12-02 08:13:01 UTC  CROP  P11 P11_c01.jpg scan_box=858,1590,1087,1704 size=700x348
2026-12-02 08:13:01 UTC  CROP  P13 P13_c01.jpg scan_box=321,1862,464,1949 size=700x426
2026-12-02 08:13:01 UTC  CROP  P14 P14_c01.jpg scan_box=699,1790,981,1915 size=700x310
2026-12-02 08:13:02 UTC  CROP  P16 P16_c01.jpg scan_box=893,1903,1122,1972 size=700x211
2026-12-02 08:13:02 UTC  CROP  P19 P19_c01.jpg scan_box=1177,2140,1359,2262 size=700x469
2026-12-02 08:13:02 UTC  CROP  P20 P20_c01.jpg scan_box=3,15,400,264 size=700x439 on=page.jpg
2026-12-02 08:13:02 UTC  CROP  P21 P21_c01.jpg scan_box=3,147,396,471 size=700x577 on=page.jpg
2026-12-02 08:13:02 UTC  CROP  P22 P22_c01.jpg scan_box=3,199,655,807 size=700x653 on=page.jpg
2026-12-02 08:13:02 UTC  CROP  P22 P22_c02.jpg scan_box=3,638,663,1282 size=700x683 on=page.jpg
2026-12-02 08:13:03 UTC  CROP  P22 P22_c03.jpg scan_box=3,1098,663,1725 size=700x665 on=page.jpg
2026-12-02 08:13:03 UTC  CROP  P22 P22_c04.jpg scan_box=3,1509,655,2152 size=700x690 on=page.jpg
2026-12-02 08:13:03 UTC  CROP  P22 P22_c05.jpg scan_box=3,1820,627,2344 size=700x588 on=page.jpg
2026-12-02 08:15:27 UTC  READINGS  places=20 letters=40 seen_sha256=28d01bec339f161098b6ebb7c1ef0c28963cc6b4a664745204898c8dc9f6af6f
2026-12-02 08:16:44 UTC  CROP  P05 P05_c03.jpg scan_box=1445,1063,1674,1182 size=700x364 on=G03
2026-12-02 08:21:09 UTC  APPLY  places=20 changed=9 page_sha256=8abdc7757dd031506dfb209a0c506f4fc0618f545eba22dda257b831178f2d9b answers_sha256=36999bf79365e616cd72af81b5405035eca13c28f1751bfb485f2b656aa2ce6d unknown_commands=0
2026-12-02 08:21:09 UTC  DONE  all conditions hold
2026-12-02 08:24:21 UTC  APPLY  places=20 changed=9 page_sha256=8abdc7757dd031506dfb209a0c506f4fc0618f545eba22dda257b831178f2d9b answers_sha256=b0ac454c3b049e7d1f98e12aaa1739b854f30e947373788d78f706b1fa263277 unknown_commands=0
2026-12-02 08:24:21 UTC  DONE  all conditions hold
2026-12-02 08:32:21 UTC  DONE  all conditions hold
```
