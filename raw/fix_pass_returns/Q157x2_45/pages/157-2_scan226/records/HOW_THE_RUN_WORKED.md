# How the run worked: Q157x2_45_157-2_226

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_45_157-2_226

Page: cote 157-2, scan 226. Written by tools/done.py from out/progress.log, 2026-12-03 18:37:37 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:26:31 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=31
2026-12-03 18:27:41 UTC  CROP  P01 P01_c01.jpg scan_box=789,59,841,165 size=343x700
2026-12-03 18:27:41 UTC  CROP  P02 P02_c01.jpg scan_box=316,143,561,236 size=700x266
2026-12-03 18:27:41 UTC  CROP  P08 P08_c01.jpg scan_box=1563,204,1663,285 size=700x567
2026-12-03 18:27:42 UTC  CROP  P12 P12_c01.jpg scan_box=401,410,612,519 size=700x362
2026-12-03 18:27:42 UTC  CROP  P12 P12_c02.jpg scan_box=643,393,897,519 size=700x347
2026-12-03 18:27:42 UTC  CROP  P15 P15_c01.jpg scan_box=902,853,1172,971 size=700x306
2026-12-03 18:27:42 UTC  CROP  P16 P16_c01.jpg scan_box=216,950,536,1066 size=700x254
2026-12-03 18:27:42 UTC  CROP  P21 P21_c01.jpg scan_box=562,1306,790,1406 size=700x307
2026-12-03 18:27:43 UTC  CROP  P25 P25_c01.jpg scan_box=1028,1489,1243,1597 size=700x352
2026-12-03 18:27:43 UTC  CROP  P28 P28_c01.jpg scan_box=1346,1819,1568,1895 size=700x240
2026-12-03 18:27:43 UTC  CROP  P32 P32_c01.jpg scan_box=22,1082,367,1514 size=559x700 on=G03
2026-12-03 18:27:43 UTC  CROP  P32 P32_c02.jpg scan_box=253,936,659,1359 size=672x700 on=G03
2026-12-03 18:29:52 UTC  READINGS  places=10 letters=10 seen_sha256=d1715a4096b6ea6f3cb6bd8a8576179b1d89e370071cc126271fbf973ebde975
2026-12-03 18:31:26 UTC  CROP  P21 P21_c02.jpg scan_box=684,1313,757,1385 size=700x690
2026-12-03 18:32:16 UTC  APPLY  places=10 changed=7 page_sha256=5852b9c47a8ab2d9f682628005ad9dc2fd9a13ed277ce341f8aba0ac7ebf089b answers_sha256=9efe983ca3a8a784076ef2545bbdc33e7ed23cc2e86cbab469480b37d4bbe70c unknown_commands=0
2026-12-03 18:32:16 UTC  DONE  all conditions hold
2026-12-03 18:37:37 UTC  DONE  all conditions hold
```
