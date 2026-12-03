# How the run worked: Q157x2_83_157-2_413

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_83_157-2_413

Page: cote 157-2, scan 413. Written by tools/done.py from out/progress.log, 2026-12-03 15:21:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 8 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:16:23 UTC  PLACES  places=12 pictures=3 his=0 placed_by_map=18
2026-12-03 15:17:18 UTC  CROP  P02 P02_c01.jpg scan_box=658,104,806,177 size=700x345
2026-12-03 15:17:18 UTC  CROP  P03 P03_c01.jpg scan_box=1193,180,1410,268 size=700x284
2026-12-03 15:17:18 UTC  CROP  P04 P04_c01.jpg scan_box=427,303,514,408 size=580x700
2026-12-03 15:17:18 UTC  CROP  P05 P05_c01.jpg scan_box=561,298,674,358 size=700x372
2026-12-03 15:17:19 UTC  CROP  P08 P08_c01.jpg scan_box=778,565,960,722 size=700x604
2026-12-03 15:17:19 UTC  CROP  P09 P09_c01.jpg scan_box=1256,686,1371,766 size=700x487
2026-12-03 15:17:19 UTC  CROP  P12 P12_c01.jpg scan_box=544,990,954,1110 size=700x205
2026-12-03 15:17:19 UTC  CROP  P14 P14_c01.jpg scan_box=554,1302,930,1435 size=700x248 on=G03
2026-12-03 15:17:20 UTC  CROP  P15 P15_c01.jpg scan_box=1071,1366,1218,1450 size=700x400 on=G03
2026-12-03 15:17:20 UTC  CROP  P16 P16_c01.jpg scan_box=235,1636,605,1744 size=700x204 on=G03
2026-12-03 15:17:20 UTC  CROP  P18 P18_c01.jpg scan_box=577,1895,825,1992 size=700x274 on=G03
2026-12-03 15:17:20 UTC  CROP  P18 P18_c02.jpg scan_box=406,1966,1049,2237 size=700x295 on=page.jpg
2026-12-03 15:18:04 UTC  CROP  P01 P01_c01.jpg scan_box=508,122,597,183 size=700x480
2026-12-03 15:18:04 UTC  CROP  P18 P18_c03.jpg scan_box=423,1910,596,2056 size=700x591 on=G03
2026-12-03 15:18:04 UTC  CROP  P10 P10_c01.jpg scan_box=1372,669,1671,776 size=700x251
2026-12-03 15:18:05 UTC  CROP  P11 P11_c01.jpg scan_box=1047,741,1334,841 size=700x244
2026-12-03 15:19:05 UTC  READINGS  places=12 letters=12 seen_sha256=8cbfddf8ef2f11629601c8d3903492ea8c5fea78de5f93dc8f9d86674768c021
2026-12-03 15:21:53 UTC  APPLY  places=12 changed=11 page_sha256=53c1dce440df5ad500edb6d05ef169249d024585037d1dda4efedd16acdffe32 answers_sha256=c3b3099437b99eb87c169cb605a55050948e2c56eed900337377bbae79822e83 unknown_commands=0
2026-12-03 15:21:53 UTC  DONE  all conditions hold
```
