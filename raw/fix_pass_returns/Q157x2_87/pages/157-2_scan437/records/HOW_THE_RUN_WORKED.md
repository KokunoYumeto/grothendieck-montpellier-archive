# How the run worked: Q157x2_87_157-2_437

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_87_157-2_437

Page: cote 157-2, scan 437. Written by tools/done.py from out/progress.log, 2026-12-03 16:12:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:01:58 UTC  PLACES  places=5 pictures=4 his=0 placed_by_map=13
2026-12-03 16:03:01 UTC  CROP  P01 P01_c01.jpg scan_box=371,104,454,175 size=700x599
2026-12-03 16:03:02 UTC  CROP  P02 P02_c01.jpg scan_box=990,156,1085,228 size=700x531
2026-12-03 16:03:02 UTC  CROP  P03 P03_c01.jpg scan_box=590,250,857,360 size=700x288
2026-12-03 16:03:02 UTC  CROP  P03 P03_c02.jpg scan_box=927,243,1189,351 size=700x289
2026-12-03 16:03:03 UTC  CROP  P04 P04_c01.jpg scan_box=1388,464,1655,582 size=700x309
2026-12-03 16:03:03 UTC  CROP  P13 P13_c01.jpg scan_box=771,2249,996,2317 size=700x212
2026-12-03 16:03:04 UTC  CROP  P10 P10_c01.jpg scan_box=1371,1663,1646,1815 size=700x387
2026-12-03 16:05:56 UTC  READINGS  places=5 letters=5 seen_sha256=ae7692ed47294bcfa1e355b4fbb22ddb9872d20c02af7be8189c8f32ed37d8e0
2026-12-03 16:09:22 UTC  CROP  P03 P03_c03.jpg scan_box=756,248,841,325 size=700x634
2026-12-03 16:12:16 UTC  APPLY  places=5 changed=5 page_sha256=7d7c081ab092a5d6424e01a99f9c3f5014bd97c5d7e8496c92cf4ac393a8d7f2 answers_sha256=16c07921fefa1778a331add99507da84c933681636669cd871b193e5ff56df5d unknown_commands=0
2026-12-03 16:12:16 UTC  DONE  all conditions hold
2026-12-03 16:12:57 UTC  DONE  all conditions hold
```
