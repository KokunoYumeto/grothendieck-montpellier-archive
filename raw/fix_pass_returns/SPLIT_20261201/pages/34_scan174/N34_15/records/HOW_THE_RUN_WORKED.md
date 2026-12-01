# How the run worked: N34_15_34_174

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_15_34_174

Page: cote 34, scan 174. Written by tools/done.py from out/progress.log, 2026-12-01 18:09:41 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |

| decided by | places |
|---|---|
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:01:55 UTC  PLACES  places=7 pictures=5 his=0 placed_by_map=9
2026-12-01 18:03:10 UTC  CROP  P03 P03_c01.jpg scan_box=239,334,387,410 size=700x359 on=page.jpg
2026-12-01 18:03:11 UTC  CROP  P09 P09_c01.jpg scan_box=497,657,621,749 size=700x519
2026-12-01 18:03:11 UTC  CROP  P09 P09_c02.jpg scan_box=697,631,1018,719 size=700x192
2026-12-01 18:03:12 UTC  CROP  P09 P09_c03.jpg scan_box=1097,665,1397,765 size=700x233
2026-12-01 18:03:12 UTC  CROP  P09 P09_c04.jpg scan_box=522,832,698,923 size=700x362
2026-12-01 18:03:13 UTC  CROP  P11 P11_c01.jpg scan_box=1112,1094,1257,1169 size=700x362
2026-12-01 18:03:13 UTC  CROP  P20 P20_c01.jpg scan_box=787,1691,876,1758 size=700x527
2026-12-01 18:03:13 UTC  CROP  P24 P24_c01.jpg scan_box=490,1868,579,1919 size=700x401
2026-12-01 18:03:13 UTC  CROP  P29 P29_c01.jpg scan_box=1526,1931,1632,2000 size=700x456
2026-12-01 18:04:08 UTC  CROP  P10 P10_c01.jpg scan_box=250,1081,431,1188 size=700x414
2026-12-01 18:04:27 UTC  READINGS  places=7 letters=13 seen_sha256=9d27de07a5e150cf3071ac5e2168e30a09a342794e9fb226b0fcf226b4f77c67
2026-12-01 18:06:57 UTC  APPLY  places=7 changed=5 page_sha256=15ec2020df3b9c048531fd3b05cb88fb33161a22ffb50be1433a1edc3aec63e6 answers_sha256=fc4bc94f08126db57e9b987b362b9f2f1755bc1d9299c601b45d7fcf18f18d23 unknown_commands=0
2026-12-01 18:06:57 UTC  DONE  all conditions hold
2026-12-01 18:09:41 UTC  DONE  all conditions hold
```
