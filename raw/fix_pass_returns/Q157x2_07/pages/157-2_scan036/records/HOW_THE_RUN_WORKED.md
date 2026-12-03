# How the run worked: Q157x2_07_157-2_036

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_07_157-2_036

Page: cote 157-2, scan 36. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 4 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:58 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=15
2026-12-03 15:46:54 UTC  CROP  P02 P02_c01.jpg scan_box=1319,168,1631,253 size=700x191
2026-12-03 15:46:55 UTC  CROP  P02 P02_c02.jpg scan_box=350,231,741,317 size=700x154
2026-12-03 15:46:56 UTC  CROP  P02 P02_c03.jpg scan_box=688,227,1058,315 size=700x166
2026-12-03 15:46:57 UTC  CROP  P04 P04_c01.jpg scan_box=825,448,1237,522 size=700x126
2026-12-03 15:46:58 UTC  CROP  P04 P04_c02.jpg scan_box=1317,440,1677,535 size=700x185
2026-12-03 15:47:00 UTC  CROP  P06 P06_c01.jpg scan_box=702,664,793,748 size=700x646
2026-12-03 15:47:01 UTC  CROP  P07 P07_c01.jpg scan_box=968,1016,1223,1104 size=700x242
2026-12-03 15:47:02 UTC  CROP  P08 P08_c01.jpg scan_box=251,1132,400,1204 size=700x338
2026-12-03 15:47:03 UTC  CROP  P09 P09_c01.jpg scan_box=418,1209,582,1286 size=700x329
2026-12-03 15:47:05 UTC  CROP  P10 P10_c01.jpg scan_box=736,1230,956,1294 size=700x204
2026-12-03 15:47:06 UTC  CROP  P11 P11_c01.jpg scan_box=745,1425,1038,1552 size=700x303
2026-12-03 15:47:07 UTC  CROP  P12 P12_c01.jpg scan_box=658,1557,815,1633 size=700x339
2026-12-03 15:47:08 UTC  CROP  P13 P13_c01.jpg scan_box=1006,1575,1095,1624 size=700x385
2026-12-03 15:47:10 UTC  CROP  P15 P15_c01.jpg scan_box=634,2198,747,2271 size=700x452
2026-12-03 15:48:31 UTC  READINGS  places=11 letters=11 seen_sha256=e28853539733aa095dc7f916725ab3fe84ab7bad6dd29107035b45f5c5408aa4
2026-12-03 15:49:45 UTC  CROP  P02 P02_c04.jpg scan_box=597,224,690,290 size=700x497
2026-12-03 15:49:46 UTC  CROP  P02 P02_c05.jpg scan_box=1080,251,1214,313 size=700x324
2026-12-03 15:51:51 UTC  APPLY  places=11 changed=10 page_sha256=5d6ba30d3849ece3352f55281e409f80d477509f9d8d3ed2d1e5b648ad270f01 answers_sha256=09dfa128bf5d58a30cbf46307e7bb266e264524a1e131109e761b4939a446106 unknown_commands=0
2026-12-03 15:51:52 UTC  DONE  all conditions hold
2026-12-03 16:00:16 UTC  DONE  all conditions hold
```
