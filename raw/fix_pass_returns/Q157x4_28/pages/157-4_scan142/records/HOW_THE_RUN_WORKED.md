# How the run worked: Q157x4_28_157-4_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_28_157-4_142

Page: cote 157-4, scan 142. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:58:51 UTC  PLACES  places=12 pictures=5 his=0 placed_by_map=28
2026-12-03 16:00:37 UTC  CROP  P02 P02_c01.jpg scan_box=224,105,431,175 size=700x237
2026-12-03 16:00:37 UTC  CROP  P07 P07_c01.jpg scan_box=523,499,601,575 size=700x682
2026-12-03 16:00:37 UTC  CROP  P09 P09_c01.jpg scan_box=631,596,765,671 size=700x392
2026-12-03 16:00:37 UTC  CROP  P11 P11_c01.jpg scan_box=538,672,721,780 size=700x413
2026-12-03 16:00:38 UTC  CROP  P12 P12_c01.jpg scan_box=546,1249,910,1353 size=700x200
2026-12-03 16:00:38 UTC  CROP  P12 P12_c02.jpg scan_box=1200,1191,1569,1269 size=700x148
2026-12-03 16:00:38 UTC  CROP  P13 P13_c01.jpg scan_box=803,1329,1072,1403 size=700x193
2026-12-03 16:00:38 UTC  CROP  P15 P15_c01.jpg scan_box=266,1765,570,1845 size=700x184
2026-12-03 16:00:38 UTC  CROP  P23 P23_c01.jpg scan_box=285,1992,540,2067 size=700x206
2026-12-03 16:00:38 UTC  CROP  P24 P24_c01.jpg scan_box=693,1966,810,2048 size=700x491
2026-12-03 16:00:39 UTC  CROP  P25 P25_c01.jpg scan_box=1238,1914,1465,2031 size=700x361
2026-12-03 16:00:39 UTC  CROP  P26 P26_c01.jpg scan_box=804,2111,884,2173 size=700x542
2026-12-03 16:00:39 UTC  CROP  P28 P28_c01.jpg scan_box=634,2190,753,2292 size=700x600
2026-12-03 16:00:39 UTC  CROP  P28 P28_c02.jpg scan_box=1018,2156,1283,2305 size=700x394
2026-12-03 16:00:39 UTC  CROP  X01 X01_c01.jpg scan_box=543,1811,670,1929 size=700x650 on=G04
2026-12-03 16:03:09 UTC  READINGS  places=12 letters=12 seen_sha256=d631728d4b9a55bc97552177dc08a01aa9883f912b43703e6c925daf918c25ed
2026-12-03 16:08:37 UTC  APPLY  places=12 changed=10 page_sha256=36760a53b7d1350c95cb8ffb19f6c36074bc611a9379513550d113e67f29636c answers_sha256=159a630eb67c25aad351c684f552f48755722cacc9d6ec6bebe4ae0d92dbcedb unknown_commands=0
2026-12-03 16:08:37 UTC  DONE  all conditions hold
2026-12-03 16:25:20 UTC  DONE  all conditions hold
```
