# How the run worked: FIXA15_43_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA15_43_187

Page: cote 43, scan 187. Written by tools/done.py from out/progress.log, 2026-12-01 11:20:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 6 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 11:03:33 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=10
2026-12-01 11:03:58 UTC  CROP  P01 P01_c01.jpg scan_box=265,68,657,143 size=700x134
2026-12-01 11:03:58 UTC  CROP  P02 P02_c01.jpg scan_box=938,90,1126,143 size=700x197
2026-12-01 11:03:58 UTC  CROP  P03 P03_c01.jpg scan_box=1330,152,1645,262 size=700x244
2026-12-01 11:03:58 UTC  CROP  P04 P04_c01.jpg scan_box=649,243,903,310 size=700x185
2026-12-01 11:03:58 UTC  CROP  P07 P07_c01.jpg scan_box=1061,624,1277,689 size=700x211
2026-12-01 11:03:58 UTC  CROP  P08 P08_c01.jpg scan_box=1127,702,1438,784 size=700x185
2026-12-01 11:04:14 UTC  CROP  P09 P09_c01.jpg scan_box=584,1146,730,1228 size=700x393
2026-12-01 11:04:14 UTC  CROP  P10 P10_c01.jpg scan_box=181,1481,298,1575 size=700x562
2026-12-01 11:04:14 UTC  CROP  P10 P10_c02.jpg scan_box=171,1588,342,1742 size=700x630
2026-12-01 11:04:15 UTC  CROP  P10 P10_c03.jpg scan_box=398,1605,567,1731 size=700x522
2026-12-01 11:04:15 UTC  CROP  P10 P10_c04.jpg scan_box=708,1487,817,1579 size=700x591
2026-12-01 11:04:15 UTC  CROP  P11 P11_c01.jpg scan_box=423,1789,672,2022 size=700x655 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P11 P11_c02.jpg scan_box=229,1759,554,1946 size=700x403 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P11 P11_c03.jpg scan_box=259,1907,554,2022 size=700x273 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P12 P12_c01.jpg scan_box=11,141,412,435 size=700x513 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P12 P12_c02.jpg scan_box=3,373,378,664 size=700x543 on=page.jpg
2026-12-01 11:04:26 UTC  CROP  P12 P12_c03.jpg scan_box=19,564,348,759 size=700x415 on=page.jpg
2026-12-01 11:04:27 UTC  CROP  P10 P10_c05.jpg scan_box=405,1733,664,1779 size=700x124
2026-12-01 11:04:53 UTC  READINGS  places=12 letters=19 seen_sha256=d92dfb5dee03eb050524216f84cd39fd4f53c8c4bc23e96ec524e318a010fc73
2026-12-01 11:05:11 UTC  CROP  P10 P10_c06.jpg scan_box=263,1789,558,1877 size=700x209 on=page.jpg
2026-12-01 11:05:11 UTC  CROP  P10 P10_c07.jpg scan_box=297,1854,565,1938 size=700x219 on=page.jpg
2026-12-01 11:05:11 UTC  CROP  P10 P10_c08.jpg scan_box=290,1927,546,2034 size=700x293 on=page.jpg
2026-12-01 11:05:11 UTC  CROP  P11 P11_c04.jpg scan_box=11,175,416,500 size=700x562 on=page.jpg
2026-12-01 11:05:11 UTC  CROP  P01 P01_c02.jpg scan_box=408,83,655,128 size=700x128
2026-12-01 11:05:11 UTC  CROP  P06 P06_c01.jpg scan_box=476,517,580,572 size=700x370
2026-12-01 11:08:51 UTC  APPLY  places=12 changed=9 page_sha256=034bd8fa1bea444600071950f62c79a38daae5836d11f27ffcdf27525a40713c answers_sha256=8d3e1c7cf23bc503717e0c77f33cba7d0fdc072735b581e8b91e1a45f3a6f12f unknown_commands=0
2026-12-01 11:08:59 UTC  APPLY  places=12 changed=9 page_sha256=180865cda388260e4addd0657bcbc3953db2ad69e21fe0abc737af68ec19c303 answers_sha256=f7c82a8ccf2e3c4fc351a417f6baa8f4654748edaa38b7fc8a8e71e672ef1561 unknown_commands=0
2026-12-01 11:09:10 UTC  DONE  all conditions hold
2026-12-01 11:20:11 UTC  DONE  all conditions hold
```
