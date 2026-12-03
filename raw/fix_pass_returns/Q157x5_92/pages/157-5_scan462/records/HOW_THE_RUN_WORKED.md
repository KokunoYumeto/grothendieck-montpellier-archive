# How the run worked: Q157x5_92_157-5_462

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_92_157-5_462

Page: cote 157-5, scan 462. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:26 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 1 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:40:09 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=15
2026-12-03 15:40:54 UTC  CROP  P02 P02_c01.jpg scan_box=1039,325,1255,425 size=700x324
2026-12-03 15:40:55 UTC  CROP  P03 P03_c01.jpg scan_box=753,786,927,858 size=700x290
2026-12-03 15:40:56 UTC  CROP  P04 P04_c01.jpg scan_box=1001,754,1635,865 size=700x123
2026-12-03 15:40:57 UTC  CROP  P04 P04_c02.jpg scan_box=195,903,413,1032 size=700x414
2026-12-03 15:40:57 UTC  CROP  P05 P05_c01.jpg scan_box=437,853,983,974 size=700x155
2026-12-03 15:40:58 UTC  CROP  P07 P07_c01.jpg scan_box=541,1349,633,1436 size=700x662
2026-12-03 15:41:00 UTC  CROP  P08 P08_c01.jpg scan_box=856,1251,1098,1347 size=700x278
2026-12-03 15:41:01 UTC  CROP  P13 P13_c01.jpg scan_box=429,1944,823,2056 size=700x199
2026-12-03 15:41:01 UTC  CROP  P15 P15_c01.jpg scan_box=667,2255,827,2342 size=700x381
2026-12-03 15:42:23 UTC  CROP  P05 P05_c02.jpg scan_box=653,843,767,904 size=700x375
2026-12-03 15:42:24 UTC  CROP  P13 P13_c02.jpg scan_box=557,1957,685,2034 size=700x421
2026-12-03 15:43:00 UTC  READINGS  places=8 letters=8 seen_sha256=e92b34afa9a8fc0850755f5eebe8cf71409f0f72edc0483d5c6dabb64b4bfb20
2026-12-03 15:45:10 UTC  APPLY  places=8 changed=4 page_sha256=21cdd5c11f6c456315edf80b98200c76ec1f2bbe1c9a3bfd41e008971cda392f answers_sha256=f0501ed5cbdd64f1c65aa568ba0515879c4fc31634b7499e4111cb8799f67aeb unknown_commands=0
2026-12-03 15:45:10 UTC  DONE  all conditions hold
2026-12-03 16:02:54 UTC  DONE  all conditions hold
2026-12-03 16:04:26 UTC  APPLY  places=8 changed=4 page_sha256=21cdd5c11f6c456315edf80b98200c76ec1f2bbe1c9a3bfd41e008971cda392f answers_sha256=f0501ed5cbdd64f1c65aa568ba0515879c4fc31634b7499e4111cb8799f67aeb unknown_commands=0
2026-12-03 16:04:26 UTC  DONE  all conditions hold
```
