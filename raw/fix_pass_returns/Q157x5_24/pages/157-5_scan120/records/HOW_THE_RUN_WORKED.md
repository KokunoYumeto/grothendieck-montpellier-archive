# How the run worked: Q157x5_24_157-5_120

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_24_157-5_120

Page: cote 157-5, scan 120. Written by tools/done.py from out/progress.log, 2026-12-03 18:49:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:00 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=16
2026-12-03 18:25:48 UTC  CROP  P02 P02_c01.jpg scan_box=1265,57,1361,175 size=569x700
2026-12-03 18:25:48 UTC  CROP  P03 P03_c01.jpg scan_box=1147,332,1588,428 size=700x152
2026-12-03 18:25:48 UTC  CROP  P04 P04_c01.jpg scan_box=1055,672,1372,759 size=700x192
2026-12-03 18:25:48 UTC  CROP  P06 P06_c01.jpg scan_box=1352,774,1637,854 size=700x196
2026-12-03 18:25:49 UTC  CROP  P07 P07_c01.jpg scan_box=314,1064,568,1166 size=700x281
2026-12-03 18:25:49 UTC  CROP  P09 P09_c01.jpg scan_box=735,1206,836,1281 size=700x520
2026-12-03 18:25:49 UTC  CROP  P10 P10_c01.jpg scan_box=1363,1129,1633,1220 size=700x236
2026-12-03 18:25:49 UTC  CROP  P12 P12_c01.jpg scan_box=1118,1372,1517,1540 size=700x295
2026-12-03 18:25:50 UTC  CROP  P13 P13_c01.jpg scan_box=355,1673,467,1773 size=700x625
2026-12-03 18:25:50 UTC  CROP  P16 P16_c01.jpg scan_box=819,2081,1213,2173 size=700x163
2026-12-03 18:26:30 UTC  CROP  P09 P09_c02.jpg scan_box=740,1233,841,1314 size=700x561
2026-12-03 18:27:04 UTC  CROP  P02 P02_c02.jpg scan_box=1121,78,1225,176 size=700x660
2026-12-03 18:27:37 UTC  READINGS  places=10 letters=10 seen_sha256=3c4d5a1f75c8f0eba156126a7fa1277e2bbe72e806999d7d171b0e70ec70b536
2026-12-03 18:29:22 UTC  CROP  X01 X01_c01.jpg scan_box=820,2004,1015,2080 size=700x273 on=G05
2026-12-03 18:29:22 UTC  CROP  X02 X02_c01.jpg scan_box=1015,1269,1127,1348 size=700x494 on=G04
2026-12-03 18:30:37 UTC  APPLY  places=10 changed=8 page_sha256=a24a83db2e101c38fbc47f5b8e90a53a647a18e015f6630d1d13b4d584d8e890 answers_sha256=4ff0ea08bfb09096cccd25645f3d4cc0f0e75760010e0720b4ccba26d79ee30f unknown_commands=0
2026-12-03 18:30:37 UTC  DONE  all conditions hold
2026-12-03 18:49:04 UTC  DONE  all conditions hold
```
