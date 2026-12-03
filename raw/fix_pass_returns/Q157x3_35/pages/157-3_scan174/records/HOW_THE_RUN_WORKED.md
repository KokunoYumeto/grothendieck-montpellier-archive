# How the run worked: Q157x3_35_157-3_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_35_157-3_174

Page: cote 157-3, scan 174. Written by tools/done.py from out/progress.log, 2026-12-03 18:22:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:18:45 UTC  PLACES  places=4 pictures=4 his=0 placed_by_map=9
2026-12-03 18:19:22 UTC  CROP  P01 P01_c01.jpg scan_box=617,954,704,1076 size=499x700
2026-12-03 18:19:22 UTC  CROP  P01 P01_c02.jpg scan_box=920,919,1056,1024 size=700x540
2026-12-03 18:19:23 UTC  CROP  P01 P01_c03.jpg scan_box=249,899,343,975 size=700x566
2026-12-03 18:19:23 UTC  CROP  P03 P03_c01.jpg scan_box=763,1336,1443,1446 size=700x113
2026-12-03 18:19:23 UTC  CROP  P05 P05_c01.jpg scan_box=259,1758,445,1853 size=700x358
2026-12-03 18:19:23 UTC  CROP  P06 P06_c01.jpg scan_box=524,1827,652,1920 size=700x509
2026-12-03 18:20:11 UTC  CROP  P03 P03_c02.jpg scan_box=1162,1328,1405,1412 size=700x242
2026-12-03 18:20:29 UTC  READINGS  places=4 letters=4 seen_sha256=7156ef9905509059fda7675d58cfde699ce34c9602c1fbb9f61c51e5d9c512ab
2026-12-03 18:21:26 UTC  CROP  X01 X01_c01.jpg scan_box=821,283,997,367 size=700x334 on=page.jpg
2026-12-03 18:21:26 UTC  CROP  X02 X02_c01.jpg scan_box=1172,2030,1277,2094 size=700x427 on=G03
2026-12-03 18:22:04 UTC  APPLY  places=4 changed=5 page_sha256=4ac744113fd61ca3c10f9074a4119d6b0591e3bb53d75aa048154779fb6962d8 answers_sha256=d4dc019d9023dc12e8bc5fef0d7422741702fab93d700e1ed8e8ff874f510fc5 unknown_commands=0
2026-12-03 18:22:04 UTC  DONE  all conditions hold
```
