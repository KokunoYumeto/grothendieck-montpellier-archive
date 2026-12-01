# How the run worked: N34_04_34_060

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_04_34_060

Page: cote 34, scan 60. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:57:05 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=16
2026-12-01 17:57:53 UTC  CROP  P04 P04_c01.jpg scan_box=538,168,1201,331 size=700x172
2026-12-01 17:57:53 UTC  CROP  P08 P08_c01.jpg scan_box=1276,383,1481,464 size=700x277
2026-12-01 17:57:53 UTC  CROP  P10 P10_c01.jpg scan_box=242,500,414,692 size=627x700
2026-12-01 17:57:54 UTC  CROP  P13 P13_c01.jpg scan_box=514,782,588,889 size=484x700
2026-12-01 17:57:54 UTC  CROP  P18 P18_c01.jpg scan_box=1049,953,1154,1031 size=700x520
2026-12-01 17:57:54 UTC  CROP  P24 P24_c01.jpg scan_box=258,1131,334,1198 size=700x617
2026-12-01 17:57:54 UTC  CROP  P27 P27_c01.jpg scan_box=1092,1681,1474,1785 size=700x191
2026-12-01 17:57:55 UTC  CROP  P32 P32_c01.jpg scan_box=236,1993,574,2071 size=700x162
2026-12-01 17:57:56 UTC  CROP  P37 P37_c01.jpg scan_box=16,1803,248,1947 size=700x434
2026-12-01 17:57:58 UTC  CROP  P37 P37_c02.jpg scan_box=24,1921,234,2034 size=700x377
2026-12-01 17:59:00 UTC  CROP  P24 P24_c02.jpg scan_box=260,1164,337,1220 size=700x509
2026-12-01 17:59:01 UTC  CROP  P37 P37_c03.jpg scan_box=49,1863,128,1924 size=700x541
2026-12-01 17:59:02 UTC  READINGS  places=9 letters=16 seen_sha256=2fc3edd90309b0ad558349068217709d06ccd4395fe85521044b08b661cfb8ef
2026-12-01 17:59:56 UTC  CROP  P18 P18_c02.jpg scan_box=1067,965,1136,1024 size=700x599
2026-12-01 18:00:42 UTC  APPLY  places=9 changed=5 page_sha256=705cf69cb610f613e6a74c9acae645e18535acaf97343d85d7591e636aa5db3f answers_sha256=3721d8e90b234879e4c851aebd93c9293663ea0a1695bf311a2a7ae5050a055c unknown_commands=0
2026-12-01 18:00:42 UTC  DONE  all conditions hold
2026-12-01 18:05:40 UTC  DONE  all conditions hold
```
