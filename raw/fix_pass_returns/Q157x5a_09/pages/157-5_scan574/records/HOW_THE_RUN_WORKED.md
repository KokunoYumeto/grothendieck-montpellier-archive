# How the run worked: Q157x5a_09_157-5_574

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5a_09_157-5_574

Page: cote 157-5, scan 574. Written by tools/done.py from out/progress.log, 2026-12-03 18:32:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| mine | 11 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 12 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:44 UTC  PLACES  places=14 pictures=6 his=0 placed_by_map=33
2026-12-03 18:26:57 UTC  CROP  P01 P01_c01.jpg scan_box=553,181,693,261 size=700x400
2026-12-03 18:26:57 UTC  CROP  P03 P03_c01.jpg scan_box=774,371,848,440 size=700x653
2026-12-03 18:26:58 UTC  CROP  P06 P06_c01.jpg scan_box=856,523,971,610 size=700x530
2026-12-03 18:26:58 UTC  CROP  P08 P08_c01.jpg scan_box=689,649,766,728 size=682x700
2026-12-03 18:26:58 UTC  CROP  P11 P11_c01.jpg scan_box=308,871,558,984 size=700x316
2026-12-03 18:26:59 UTC  CROP  P12 P12_c01.jpg scan_box=928,790,1056,893 size=700x563
2026-12-03 18:26:59 UTC  CROP  P16 P16_c01.jpg scan_box=449,1376,660,1477 size=700x335
2026-12-03 18:27:00 UTC  CROP  P17 P17_c01.jpg scan_box=1131,1327,1237,1405 size=700x515
2026-12-03 18:27:00 UTC  CROP  P19 P19_c01.jpg scan_box=858,1429,996,1519 size=700x457
2026-12-03 18:27:01 UTC  CROP  P23 P23_c01.jpg scan_box=478,1617,790,1753 size=700x305
2026-12-03 18:27:01 UTC  CROP  P24 P24_c01.jpg scan_box=1119,1621,1216,1700 size=700x570
2026-12-03 18:27:02 UTC  CROP  P29 P29_c01.jpg scan_box=1548,1879,1669,1998 size=700x688
2026-12-03 18:27:02 UTC  CROP  P30 P30_c01.jpg scan_box=929,2044,1016,2132 size=692x700
2026-12-03 18:27:03 UTC  CROP  P32 P32_c01.jpg scan_box=475,2281,643,2346 size=700x271
2026-12-03 18:27:03 UTC  CROP  P14 P14_c01.jpg scan_box=1067,1151,1193,1238 size=700x483 on=G04
2026-12-03 18:28:19 UTC  READINGS  places=14 letters=14 seen_sha256=afbb373e480233c4b36052ea9ec4cd6c21dc4251a09425ab126f4ba54c1a44cb
2026-12-03 18:29:40 UTC  CROP  P32 P32_c02.jpg scan_box=567,2281,603,2310 size=700x564
2026-12-03 18:32:06 UTC  APPLY  places=14 changed=12 page_sha256=3c869171823bde43f8adbc4840c5d291a4c0f44557a3be8a0dff96eb1765bd7f answers_sha256=5a6c8ca74e12884d1ff2d56155ba6109186a05c4a8f7f3a119893a57ede172c8 unknown_commands=0
2026-12-03 18:32:06 UTC  DONE  all conditions hold
2026-12-03 18:32:28 UTC  DONE  all conditions hold
```
