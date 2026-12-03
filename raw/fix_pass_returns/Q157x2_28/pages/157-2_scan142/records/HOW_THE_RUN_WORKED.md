# How the run worked: Q157x2_28_157-2_142

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_28_157-2_142

Page: cote 157-2, scan 142. Written by tools/done.py from out/progress.log, 2026-12-03 18:34:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:29:17 UTC  PLACES  places=7 pictures=3 his=0 placed_by_map=12
2026-12-03 18:29:56 UTC  CROP  P01 P01_c01.jpg scan_box=230,276,389,354 size=700x343
2026-12-03 18:29:57 UTC  CROP  P03 P03_c01.jpg scan_box=557,508,977,619 size=700x185
2026-12-03 18:29:57 UTC  CROP  P03 P03_c02.jpg scan_box=977,493,1432,617 size=700x191
2026-12-03 18:29:57 UTC  CROP  P06 P06_c01.jpg scan_box=793,948,898,1043 size=700x633
2026-12-03 18:29:57 UTC  CROP  P08 P08_c01.jpg scan_box=659,1118,755,1213 size=700x693
2026-12-03 18:29:57 UTC  CROP  P08 P08_c02.jpg scan_box=1343,1066,1588,1181 size=700x329
2026-12-03 18:29:57 UTC  CROP  P09 P09_c01.jpg scan_box=1159,1915,1465,2013 size=700x224
2026-12-03 18:29:58 UTC  CROP  P10 P10_c01.jpg scan_box=1068,2031,1161,2081 size=700x376
2026-12-03 18:29:58 UTC  CROP  P12 P12_c01.jpg scan_box=562,2197,778,2296 size=700x321
2026-12-03 18:30:50 UTC  READINGS  places=7 letters=7 seen_sha256=82cd525e177f85919ccf8e407e9490a519bcf13309c35c7f40a0cbf946e3ef3f
2026-12-03 18:31:57 UTC  CROP  P06 P06_c02.jpg scan_box=1433,921,1536,999 size=700x530
2026-12-03 18:34:03 UTC  APPLY  places=7 changed=6 page_sha256=0b6960be7f9916046d354ae0716b93c7e6f6282906c12cf134402ac784c8c878 answers_sha256=f69813850ca1c30c6471a3c2729dee9f0513341443b00abe9239252d768bf355 unknown_commands=0
2026-12-03 18:34:03 UTC  DONE  all conditions hold
2026-12-03 18:34:29 UTC  DONE  all conditions hold
```
