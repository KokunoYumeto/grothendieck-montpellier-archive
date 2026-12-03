# How the run worked: Q157x5_09_157-5_044

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_09_157-5_044

Page: cote 157-5, scan 44. Written by tools/done.py from out/progress.log, 2026-12-03 16:07:15 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:00:07 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=12
2026-12-03 16:01:30 UTC  CROP  P01 P01_c01.jpg scan_box=822,114,936,196 size=700x504
2026-12-03 16:01:30 UTC  CROP  P02 P02_c01.jpg scan_box=553,263,744,323 size=700x220
2026-12-03 16:01:30 UTC  CROP  P04 P04_c01.jpg scan_box=1040,540,1397,635 size=700x186
2026-12-03 16:01:30 UTC  CROP  P05 P05_c01.jpg scan_box=605,838,904,921 size=700x194
2026-12-03 16:01:31 UTC  CROP  P07 P07_c01.jpg scan_box=1191,989,1445,1070 size=700x223
2026-12-03 16:01:31 UTC  CROP  P09 P09_c01.jpg scan_box=508,1839,751,1935 size=700x277
2026-12-03 16:01:31 UTC  CROP  P10 P10_c01.jpg scan_box=627,2069,849,2150 size=700x255
2026-12-03 16:01:31 UTC  CROP  P12 P12_c01.jpg scan_box=715,2232,795,2315 size=675x700 on=G06
2026-12-03 16:03:18 UTC  READINGS  places=8 letters=8 seen_sha256=da61828d98be97f22d1e5185c850331e702813b5b2ac94d5292672e04257ea16
2026-12-03 16:04:53 UTC  CROP  P02 P02_c02.jpg scan_box=263,235,345,314 size=700x674
2026-12-03 16:04:53 UTC  CROP  P12 P12_c02.jpg scan_box=957,2245,1051,2299 size=700x402 on=G06
2026-12-03 16:07:15 UTC  APPLY  places=8 changed=7 page_sha256=2ebab233de80748c593f42ad10f2a34681127be785d02ba37d04df646edf9cb9 answers_sha256=5a0ac4cd1e9e122406a35a2b969c0b6a173ba472ad4c1f68954d7b27cde33eb9 unknown_commands=0
2026-12-03 16:07:15 UTC  DONE  all conditions hold
```
