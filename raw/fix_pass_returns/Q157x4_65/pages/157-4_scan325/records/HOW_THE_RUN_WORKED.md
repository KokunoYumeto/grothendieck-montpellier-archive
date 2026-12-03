# How the run worked: Q157x4_65_157-4_325

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_65_157-4_325

Page: cote 157-4, scan 325. Written by tools/done.py from out/progress.log, 2026-12-03 15:56:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 8 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:50:57 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=25
2026-12-03 15:52:19 UTC  CROP  P01 P01_c01.jpg scan_box=674,99,751,172 size=700x664
2026-12-03 15:52:19 UTC  CROP  P09 P09_c01.jpg scan_box=305,814,689,963 size=700x272
2026-12-03 15:52:20 UTC  CROP  P10 P10_c01.jpg scan_box=1187,719,1352,833 size=700x484
2026-12-03 15:52:20 UTC  CROP  P12 P12_c01.jpg scan_box=1131,837,1426,966 size=700x306
2026-12-03 15:52:20 UTC  CROP  P18 P18_c01.jpg scan_box=856,1682,1405,1815 size=700x170
2026-12-03 15:52:20 UTC  CROP  P19 P19_c01.jpg scan_box=1400,1730,1663,1851 size=700x322
2026-12-03 15:52:21 UTC  CROP  P20 P20_c01.jpg scan_box=274,1976,421,2083 size=700x510 on=G04
2026-12-03 15:52:21 UTC  CROP  P21 P21_c01.jpg scan_box=458,1968,593,2060 size=700x477
2026-12-03 15:52:21 UTC  CROP  P21 P21_c02.jpg scan_box=911,1915,1054,2005 size=700x441
2026-12-03 15:52:21 UTC  CROP  P22 P22_c01.jpg scan_box=878,2031,1111,2159 size=700x385 on=G04
2026-12-03 15:52:21 UTC  CROP  P24 P24_c01.jpg scan_box=1312,2036,1659,2156 size=700x242
2026-12-03 15:52:22 UTC  CROP  P25 P25_c01.jpg scan_box=1479,2133,1672,2243 size=700x399
2026-12-03 15:53:42 UTC  READINGS  places=11 letters=11 seen_sha256=84029bda842ae916b39a5f115a0326df596375709b5eda8aceed4ce9f17a022a
2026-12-03 15:55:28 UTC  CROP  P18 P18_c02.jpg scan_box=1374,1658,1525,1767 size=700x505
2026-12-03 15:56:45 UTC  APPLY  places=11 changed=9 page_sha256=dccdd980106af38b75a1da8dd2e9f45e712284d0dbaca43b132b88d9fb96ca50 answers_sha256=243d22c7d0b48f8a67ba686e452e33140c854040c00a0a45ccab339c459db5c0 unknown_commands=0
2026-12-03 15:56:45 UTC  DONE  all conditions hold
```
