# How the run worked: Q157x3_32_157-3_157

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x3_32_157-3_157

Page: cote 157-3, scan 157. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:30:26 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=18
2026-12-03 15:30:54 UTC  CROP  P01 P01_c01.jpg scan_box=373,128,485,212 size=700x525
2026-12-03 15:30:54 UTC  CROP  P03 P03_c01.jpg scan_box=1099,108,1285,172 size=700x241
2026-12-03 15:30:55 UTC  CROP  P04 P04_c01.jpg scan_box=657,264,986,350 size=700x183
2026-12-03 15:30:56 UTC  CROP  P06 P06_c01.jpg scan_box=1312,382,1509,494 size=700x398
2026-12-03 15:30:56 UTC  CROP  P07 P07_c01.jpg scan_box=670,723,1019,864 size=700x283
2026-12-03 15:31:38 UTC  READINGS  places=5 letters=5 seen_sha256=7e4d6cf55be137bf8eb2d84e1b3d4ad5a6435d11a0ced8edb584eb8c7517d59e
2026-12-03 15:32:05 UTC  CROP  P04 P04_c02.jpg scan_box=218,309,304,381 size=700x586
2026-12-03 15:32:06 UTC  CROP  X01 X01_c01.jpg scan_box=386,1329,596,1410 size=700x270 on=G03
2026-12-03 15:32:53 UTC  APPLY  places=5 changed=6 page_sha256=f85fd4983441f0f8a91dd25aacae5b7c628672503d9888392b82735b3299427d answers_sha256=93f76c698baf9804f97c5e5c1b6d1ce9c56925ec923a44ad295023344aa4db2e unknown_commands=0
2026-12-03 15:32:53 UTC  DONE  all conditions hold
```
