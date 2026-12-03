# How the run worked: Q157x1_50_157-1_255

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_50_157-1_255

Page: cote 157-1, scan 255. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:59:11 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=14
2026-12-03 16:00:16 UTC  CROP  P01 P01_c01.jpg scan_box=668,157,831,256 size=700x425
2026-12-03 16:00:16 UTC  CROP  P03 P03_c01.jpg scan_box=380,521,614,608 size=700x260
2026-12-03 16:00:16 UTC  CROP  P04 P04_c01.jpg scan_box=592,673,701,764 size=700x584
2026-12-03 16:00:16 UTC  CROP  P04 P04_c02.jpg scan_box=1030,745,1244,836 size=700x298
2026-12-03 16:00:17 UTC  CROP  P07 P07_c01.jpg scan_box=217,1011,512,1124 size=700x268
2026-12-03 16:00:17 UTC  CROP  P08 P08_c01.jpg scan_box=309,1140,364,1219 size=487x700
2026-12-03 16:00:17 UTC  CROP  P09 P09_c01.jpg scan_box=803,1203,1151,1337 size=700x270
2026-12-03 16:00:17 UTC  CROP  P10 P10_c01.jpg scan_box=328,1361,625,1448 size=700x205
2026-12-03 16:00:17 UTC  CROP  P11 P11_c01.jpg scan_box=957,1358,1286,1481 size=700x262
2026-12-03 16:00:18 UTC  CROP  P12 P12_c01.jpg scan_box=446,1628,774,1739 size=700x237
2026-12-03 16:00:18 UTC  CROP  P13 P13_c01.jpg scan_box=1135,1598,1477,1677 size=700x162
2026-12-03 16:00:18 UTC  CROP  P14 P14_c01.jpg scan_box=536,1847,704,1950 size=700x429
2026-12-03 16:00:18 UTC  CROP  P14 P14_c02.jpg scan_box=1087,1814,1318,1946 size=700x400
2026-12-03 16:00:18 UTC  CROP  P14 P14_c03.jpg scan_box=587,1988,837,2167 size=700x501
2026-12-03 16:01:58 UTC  READINGS  places=11 letters=11 seen_sha256=c3ac6b1ccf15058823d93765b3ff85e8a22ec11b1d38162af25cf940df72f1e5
2026-12-03 16:04:43 UTC  CROP  X01 X01_c01.jpg scan_box=484,428,704,514 size=700x274 on=G01
2026-12-03 16:09:56 UTC  READINGS  places=11 letters=11 seen_sha256=f26fdecbfc12e6a70264b7d53b60a7ea7dff48de7cd123d24e7ec3dac3f34ea5
2026-12-03 16:09:56 UTC  APPLY  places=11 changed=9 page_sha256=e6dd9a2ee87e398c4b7c38e7044204111d466a1da6cebbcb033b2ab1b0cae8a5 answers_sha256=9875f1db91d18bba8c1c4879ffe6f037dce7b2d6141a468dbcf4eae5a27446d3 unknown_commands=0
2026-12-03 16:09:56 UTC  DONE  all conditions hold
2026-12-03 16:24:32 UTC  DONE  all conditions hold
```
