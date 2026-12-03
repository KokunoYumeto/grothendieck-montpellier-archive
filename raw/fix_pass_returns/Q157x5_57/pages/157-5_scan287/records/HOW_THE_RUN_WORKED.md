# How the run worked: Q157x5_57_157-5_287

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_57_157-5_287

Page: cote 157-5, scan 287. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:53 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=21
2026-12-03 15:45:00 UTC  CROP  P01 P01_c01.jpg scan_box=606,156,797,244 size=700x323
2026-12-03 15:45:00 UTC  CROP  P06 P06_c01.jpg scan_box=1135,473,1469,551 size=700x163
2026-12-03 15:45:01 UTC  CROP  P09 P09_c01.jpg scan_box=1219,897,1331,963 size=700x412
2026-12-03 15:45:01 UTC  CROP  P12 P12_c01.jpg scan_box=649,991,1128,1091 size=700x146
2026-12-03 15:45:01 UTC  CROP  P19 P19_c01.jpg scan_box=1098,1341,1289,1417 size=700x279
2026-12-03 15:45:02 UTC  CROP  P20 P20_c01.jpg scan_box=1404,1327,1519,1398 size=700x432
2026-12-03 15:45:02 UTC  CROP  P21 P21_c01.jpg scan_box=641,2136,1031,2278 size=700x255
2026-12-03 15:46:19 UTC  READINGS  places=7 letters=7 seen_sha256=2f26fe2f79f6de1d0379c0a72575c558712e6f13ab7128468a70bf9e008e78ff
2026-12-03 15:47:21 UTC  CROP  P21 P21_c02.jpg scan_box=721,1902,873,1984 size=700x378
2026-12-03 15:47:22 UTC  CROP  P21 P21_c03.jpg scan_box=1280,2241,1432,2323 size=700x378
2026-12-03 15:47:22 UTC  CROP  X01 X01_c01.jpg scan_box=1485,292,1561,339 size=700x433 on=G01
2026-12-03 15:47:22 UTC  CROP  X02 X02_c01.jpg scan_box=380,1313,481,1379 size=700x457 on=G04
2026-12-03 15:48:43 UTC  APPLY  places=7 changed=7 page_sha256=3970c75eec45fd7d61d1870350c11c8cb1679ed6daaa0108407fac1c2b99f44d answers_sha256=0bc732ab9097fdd9b8dd691ee858a3339573443f12375a44056a8a4c57c05b98 unknown_commands=0
2026-12-03 15:48:43 UTC  DONE  all conditions hold
2026-12-03 16:02:18 UTC  DONE  all conditions hold
```
