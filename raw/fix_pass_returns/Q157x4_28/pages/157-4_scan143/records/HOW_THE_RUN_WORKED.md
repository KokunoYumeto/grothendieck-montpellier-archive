# How the run worked: Q157x4_28_157-4_143

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_28_157-4_143

Page: cote 157-4, scan 143. Written by tools/done.py from out/progress.log, 2026-12-03 16:25:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 4 |
| medium | 2 |

Flags (out/flags.tsv): 4.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:08:38 UTC  PLACES  places=11 pictures=4 his=0 placed_by_map=28
2026-12-03 16:10:11 UTC  CROP  P01 P01_c01.jpg scan_box=221,114,327,179 size=700x429
2026-12-03 16:10:12 UTC  CROP  P05 P05_c01.jpg scan_box=639,241,731,314 size=700x555
2026-12-03 16:10:12 UTC  CROP  P05 P05_c02.jpg scan_box=753,236,1061,325 size=700x202
2026-12-03 16:10:12 UTC  CROP  P06 P06_c01.jpg scan_box=1341,328,1465,382 size=700x305
2026-12-03 16:10:12 UTC  CROP  P07 P07_c01.jpg scan_box=1466,315,1632,391 size=700x320
2026-12-03 16:10:12 UTC  CROP  P08 P08_c01.jpg scan_box=366,479,438,539 size=700x583
2026-12-03 16:10:13 UTC  CROP  P14 P14_c01.jpg scan_box=781,594,849,659 size=700x669
2026-12-03 16:10:13 UTC  CROP  P17 P17_c01.jpg scan_box=1394,850,1640,943 size=700x265
2026-12-03 16:10:13 UTC  CROP  P18 P18_c01.jpg scan_box=1122,1042,1504,1162 size=700x220
2026-12-03 16:10:13 UTC  CROP  P19 P19_c01.jpg scan_box=1116,1160,1215,1233 size=700x516
2026-12-03 16:10:13 UTC  CROP  P20 P20_c01.jpg scan_box=778,1332,1088,1447 size=700x260
2026-12-03 16:10:14 UTC  CROP  P20 P20_c02.jpg scan_box=1127,1441,1363,1561 size=700x356
2026-12-03 16:10:14 UTC  CROP  P24 P24_c01.jpg scan_box=1256,1712,1369,1806 size=700x582
2026-12-03 16:12:56 UTC  READINGS  places=11 letters=11 seen_sha256=4a2f91a9e9cecfdd8944f6c5e0bb30542340e8743c5bf783982cf1edc6f34f5f
2026-12-03 16:16:21 UTC  APPLY  places=11 changed=9 page_sha256=1ef3d8a0d15f7f0c2ef33cbf83d373b0b5aabf6f6e694eb30a7c161310fced6e answers_sha256=afe8769c89255824c48fd2c8fd7e7852464b51ef0e07ec68329f0f385007b89e unknown_commands=0
2026-12-03 16:16:21 UTC  DONE  all conditions hold
2026-12-03 16:20:13 UTC  DONE  all conditions hold
2026-12-03 16:25:20 UTC  DONE  all conditions hold
```
