# How the run worked: Q157x3_14_157-3_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_14_157-3_067

Page: cote 157-3, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 15:53:02 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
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
| SKELETON | 4 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:44:54 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=31
2026-12-03 15:46:38 UTC  CROP  P02 P02_c01.jpg scan_box=921,168,1028,221 size=700x347
2026-12-03 15:46:38 UTC  CROP  P03 P03_c01.jpg scan_box=216,328,471,419 size=700x250
2026-12-03 15:46:39 UTC  CROP  P05 P05_c01.jpg scan_box=828,311,986,376 size=700x288
2026-12-03 15:46:39 UTC  CROP  P07 P07_c01.jpg scan_box=576,368,907,467 size=700x209
2026-12-03 15:46:39 UTC  CROP  P08 P08_c01.jpg scan_box=1049,528,1195,597 size=700x331
2026-12-03 15:46:39 UTC  CROP  P08 P08_c02.jpg scan_box=696,479,806,546 size=700x426
2026-12-03 15:46:40 UTC  CROP  P09 P09_c01.jpg scan_box=745,616,865,708 size=700x537
2026-12-03 15:46:40 UTC  CROP  P10 P10_c01.jpg scan_box=1254,593,1365,670 size=700x486
2026-12-03 15:46:40 UTC  CROP  P11 P11_c01.jpg scan_box=911,753,1029,800 size=700x279
2026-12-03 15:46:40 UTC  CROP  P12 P12_c01.jpg scan_box=234,844,547,932 size=700x197
2026-12-03 15:46:41 UTC  CROP  P13 P13_c01.jpg scan_box=729,808,1011,872 size=700x159
2026-12-03 15:46:41 UTC  CROP  P17 P17_c01.jpg scan_box=1314,981,1470,1047 size=700x296
2026-12-03 15:47:47 UTC  READINGS  places=11 letters=11 seen_sha256=0a4d36ffb5d5622b092c99415bf624c8efb772e6e518336bfe3a6a450b17711a
2026-12-03 15:50:15 UTC  CROP  P17 P17_c02.jpg scan_box=1472,977,1586,1045 size=700x418
2026-12-03 15:50:16 UTC  CROP  P13 P13_c02.jpg scan_box=1299,785,1503,859 size=700x254
2026-12-03 15:53:02 UTC  APPLY  places=11 changed=7 page_sha256=898b3589501dde2afa1cd75c560e9e888715ace534ba89927c2e1dfa67fe0f60 answers_sha256=b09cdb7a205fc1cd5f8464c0787de7aba5424d15c7feb7cd12b912dffa1863c0 unknown_commands=0
2026-12-03 15:53:02 UTC  DONE  all conditions hold
```
