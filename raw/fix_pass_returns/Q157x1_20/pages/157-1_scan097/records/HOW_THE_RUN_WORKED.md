# How the run worked: Q157x1_20_157-1_097

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_20_157-1_097

Page: cote 157-1, scan 97. Written by tools/done.py from out/progress.log, 2026-12-03 15:50:40 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:46:08 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=13
2026-12-03 15:46:47 UTC  CROP  P01 P01_c01.jpg scan_box=320,192,476,275 size=700x372
2026-12-03 15:46:47 UTC  CROP  P01 P01_c02.jpg scan_box=1126,190,1492,273 size=700x159
2026-12-03 15:46:47 UTC  CROP  P01 P01_c03.jpg scan_box=1292,284,1468,408 size=700x493
2026-12-03 15:46:48 UTC  CROP  P01 P01_c04.jpg scan_box=603,472,846,578 size=700x305
2026-12-03 15:46:48 UTC  CROP  P04 P04_c01.jpg scan_box=621,1173,764,1244 size=700x348
2026-12-03 15:46:48 UTC  CROP  P06 P06_c01.jpg scan_box=1043,1495,1330,1585 size=700x220
2026-12-03 15:46:48 UTC  CROP  P07 P07_c01.jpg scan_box=1455,1476,1648,1575 size=700x359
2026-12-03 15:46:49 UTC  CROP  P08 P08_c01.jpg scan_box=1163,1677,1586,1780 size=700x170
2026-12-03 15:46:49 UTC  CROP  P09 P09_c01.jpg scan_box=983,1999,1248,2097 size=700x259
2026-12-03 15:46:49 UTC  CROP  P11 P11_c01.jpg scan_box=1331,2141,1559,2235 size=700x289
2026-12-03 15:46:49 UTC  CROP  P12 P12_c01.jpg scan_box=314,2264,491,2346 size=700x324
2026-12-03 15:46:50 UTC  CROP  P12 P12_c02.jpg scan_box=504,2257,736,2343 size=700x259
2026-12-03 15:48:09 UTC  READINGS  places=8 letters=8 seen_sha256=f6f28afba89a6ba87b910d323de381050b8ce9afe7bdb710bd399d83ec154df2
2026-12-03 15:50:39 UTC  APPLY  places=8 changed=7 page_sha256=c8205fcd9f8a60c6b0bca20391e8182c447974c553b788d091f18a98c9e9f752 answers_sha256=b204ade093f9b76aa431c0fa8076658689f442e424a63481272d1d5d223e4ae0 unknown_commands=0
2026-12-03 15:50:40 UTC  DONE  all conditions hold
```
