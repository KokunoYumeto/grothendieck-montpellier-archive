# How the run worked: Q157x2_05_157-2_024

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_05_157-2_024

Page: cote 157-2, scan 24. Written by tools/done.py from out/progress.log, 2026-12-03 18:45:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| mine | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:40:26 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=13
2026-12-03 18:40:56 UTC  CROP  P01 P01_c01.jpg scan_box=872,128,1168,207 size=700x187
2026-12-03 18:40:56 UTC  CROP  P02 P02_c01.jpg scan_box=499,263,910,369 size=700x181
2026-12-03 18:40:56 UTC  CROP  P02 P02_c02.jpg scan_box=901,251,1145,358 size=700x307
2026-12-03 18:40:57 UTC  CROP  P03 P03_c01.jpg scan_box=349,393,484,464 size=700x368
2026-12-03 18:40:57 UTC  CROP  P04 P04_c01.jpg scan_box=1139,359,1477,455 size=700x199
2026-12-03 18:40:57 UTC  CROP  P06 P06_c01.jpg scan_box=601,743,1056,843 size=700x154
2026-12-03 18:40:57 UTC  CROP  P08 P08_c01.jpg scan_box=1328,1146,1630,1232 size=700x199
2026-12-03 18:40:57 UTC  CROP  P11 P11_c01.jpg scan_box=646,1729,832,1829 size=700x376
2026-12-03 18:40:57 UTC  CROP  P12 P12_c01.jpg scan_box=580,1871,996,1971 size=700x168
2026-12-03 18:40:58 UTC  CROP  P13 P13_c01.jpg scan_box=568,2112,947,2209 size=700x179
2026-12-03 18:40:58 UTC  CROP  P13 P13_c02.jpg scan_box=944,2083,1275,2193 size=700x233
2026-12-03 18:40:58 UTC  CROP  P13 P13_c03.jpg scan_box=1248,2055,1557,2173 size=700x267
2026-12-03 18:41:56 UTC  CROP  P06 P06_c02.jpg scan_box=837,778,904,836 size=700x606
2026-12-03 18:42:36 UTC  READINGS  places=9 letters=9 seen_sha256=c1899bcc84243c4b0af13450b05d54bbedbaa4eeed4662d5ec2634d1f6afed28
2026-12-03 18:44:12 UTC  CROP  X01 X01_c01.jpg scan_box=645,1432,903,1511 size=700x214 on=G04
2026-12-03 18:44:12 UTC  CROP  X02 X02_c01.jpg scan_box=792,2268,998,2340 size=700x245 on=G05
2026-12-03 18:45:34 UTC  APPLY  places=9 changed=9 page_sha256=3366ea42341fe0357984f58a7e1f7ce9cc7f533c0f62e58100f380ff1f5df03c answers_sha256=726aeb938543c4a56cc4c5edd4c481a849d17176be4328bddce68d60edf97719 unknown_commands=0
2026-12-03 18:45:35 UTC  DONE  all conditions hold
```
