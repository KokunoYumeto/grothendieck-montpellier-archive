# How the run worked: Q64_13_64_012

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_13_64_012

Page: cote 64, scan 12. Written by tools/done.py from out/progress.log, 2026-12-03 14:13:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 10 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |
| kept, without a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:05:17 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=20
2026-12-03 14:07:05 UTC  CROP  P04 P04_c01.jpg scan_box=635,676,745,742 size=700x420
2026-12-03 14:07:06 UTC  CROP  P04 P04_c02.jpg scan_box=755,675,1005,741 size=700x185
2026-12-03 14:07:06 UTC  CROP  P05 P05_c01.jpg scan_box=1290,735,1425,797 size=700x321
2026-12-03 14:07:06 UTC  CROP  P06 P06_c01.jpg scan_box=498,800,554,853 size=700x662
2026-12-03 14:07:06 UTC  CROP  P08 P08_c01.jpg scan_box=1252,787,1397,852 size=700x314
2026-12-03 14:07:06 UTC  CROP  P10 P10_c01.jpg scan_box=1416,854,1572,914 size=700x269
2026-12-03 14:07:06 UTC  CROP  P12 P12_c01.jpg scan_box=1074,1004,1638,1114 size=700x137
2026-12-03 14:07:07 UTC  CROP  P14 P14_c01.jpg scan_box=286,1542,502,1635 size=700x301
2026-12-03 14:07:07 UTC  CROP  P17 P17_c01.jpg scan_box=288,1770,504,1860 size=700x292
2026-12-03 14:07:07 UTC  CROP  P18 P18_c01.jpg scan_box=858,1720,985,1795 size=700x413
2026-12-03 14:07:07 UTC  CROP  P20 P20_c01.jpg scan_box=591,1819,790,1894 size=700x264
2026-12-03 14:07:07 UTC  CROP  P21 P21_c01.jpg scan_box=1155,1290,1671,1558 size=700x364 on=G04
2026-12-03 14:07:07 UTC  CROP  P22 P22_c01.jpg scan_box=1027,1954,1651,2320 size=700x411 on=G05
2026-12-03 14:07:08 UTC  CROP  P23 P23_c01.jpg scan_box=49,2179,545,2349 size=700x240 on=G05
2026-12-03 14:07:08 UTC  CROP  P23 P23_c02.jpg scan_box=521,2171,1008,2342 size=700x246 on=G05
2026-12-03 14:08:20 UTC  READINGS  places=15 letters=28 seen_sha256=faa4e046944df5434e0d98a0d0774b567c03eb3a05f07553eadc8e8891052adc
2026-12-03 14:09:49 UTC  CROP  P12 P12_c02.jpg scan_box=276,1136,427,1209 size=700x338
2026-12-03 14:09:49 UTC  CROP  P21 P21_c02.jpg scan_box=1361,1447,1500,1520 size=700x368 on=G04
2026-12-03 14:09:49 UTC  CROP  P14 P14_c02.jpg scan_box=294,1546,380,1626 size=700x651 on=G04
2026-12-03 14:13:18 UTC  APPLY  places=15 changed=6 page_sha256=1a1ab0603fd5ae206174c61aec4ad3034a72beeb79f6f828dcdc48ff5b87b92e answers_sha256=86b53916bd3f9fb9edd13df965332186dc751aaf30deb8f2f91546cd3c8dbd54 unknown_commands=0
2026-12-03 14:13:18 UTC  DONE  all conditions hold
```
