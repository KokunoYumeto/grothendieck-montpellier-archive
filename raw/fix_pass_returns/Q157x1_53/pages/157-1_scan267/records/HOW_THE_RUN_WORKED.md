# How the run worked: Q157x1_53_157-1_267

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x1_53_157-1_267

Page: cote 157-1, scan 267. Written by tools/done.py from out/progress.log, 2026-12-03 18:50:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:37:59 UTC  PLACES  places=6 pictures=4 his=0 placed_by_map=14
2026-12-03 18:38:21 UTC  CROP  P01 P01_c01.jpg scan_box=1172,214,1281,298 size=700x539
2026-12-03 18:38:21 UTC  CROP  P03 P03_c01.jpg scan_box=1052,438,1200,520 size=700x388
2026-12-03 18:38:21 UTC  CROP  P04 P04_c01.jpg scan_box=1213,438,1401,536 size=700x365
2026-12-03 18:38:21 UTC  CROP  P05 P05_c01.jpg scan_box=1398,435,1568,519 size=700x346
2026-12-03 18:38:21 UTC  CROP  P06 P06_c01.jpg scan_box=692,540,1103,639 size=700x169
2026-12-03 18:38:22 UTC  CROP  P10 P10_c01.jpg scan_box=293,1059,1164,1157 size=700x79
2026-12-03 18:38:22 UTC  CROP  P10 P10_c02.jpg scan_box=586,1533,1298,1684 size=700x148
2026-12-03 18:38:22 UTC  CROP  P10 P10_c03.jpg scan_box=473,1325,1016,1413 size=700x113
2026-12-03 18:38:53 UTC  READINGS  places=6 letters=6 seen_sha256=cc79828aa6471baac96fc3fbac608105a1155dd9fdef50e074d3f43090dfb33d
2026-12-03 18:39:50 UTC  APPLY  places=6 changed=6 page_sha256=49dd863ab0c79eb5e7fc793e452b98a311489c340f29e3372e737fd1e061b758 answers_sha256=390fed7020da9ea2e646fb9be28a7ae35a026d7badb3a6b24eb4aa3fa5947baa unknown_commands=0
2026-12-03 18:39:50 UTC  DONE  all conditions hold
2026-12-03 18:50:32 UTC  DONE  all conditions hold
```
