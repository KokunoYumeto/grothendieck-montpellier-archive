# How the run worked: Q157x5_14_157-5_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_14_157-5_072

Page: cote 157-5, scan 72. Written by tools/done.py from out/progress.log, 2026-12-03 20:47:10 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:43:40 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=17
2026-12-03 20:43:48 UTC  CROP  P01 P01_c01.jpg scan_box=244,509,626,600 size=700x167
2026-12-03 20:43:48 UTC  CROP  P04 P04_c01.jpg scan_box=253,607,608,710 size=700x203
2026-12-03 20:43:48 UTC  CROP  P05 P05_c01.jpg scan_box=1268,549,1363,629 size=700x589
2026-12-03 20:43:48 UTC  CROP  P06 P06_c01.jpg scan_box=1370,551,1482,636 size=700x531
2026-12-03 20:43:48 UTC  CROP  P08 P08_c01.jpg scan_box=1400,1011,1652,1110 size=700x275
2026-12-03 20:43:48 UTC  CROP  P09 P09_c01.jpg scan_box=279,1217,460,1339 size=700x472
2026-12-03 20:43:48 UTC  CROP  P10 P10_c01.jpg scan_box=600,1270,1040,1395 size=700x199
2026-12-03 20:43:49 UTC  CROP  P10 P10_c02.jpg scan_box=1012,1243,1480,1369 size=700x188
2026-12-03 20:43:49 UTC  CROP  P10 P10_c03.jpg scan_box=290,1423,603,1526 size=700x230
2026-12-03 20:43:49 UTC  CROP  P17 P17_c01.jpg scan_box=834,1808,1619,1932 size=700x111
2026-12-03 20:44:04 UTC  READINGS  places=8 letters=8 seen_sha256=f4d505766d4165d816d31339a39e576018e54c308945de98b59a25fefc20196c
2026-12-03 20:44:28 UTC  APPLY  places=8 changed=5 page_sha256=0371d659947f2c575961af4947bca458fe77ca5dc831377cb946e97002dd17f8 answers_sha256=e99e12e26555f0dc0efdabf19aab334c647919cd69fb99c9e29b2ced9bd39959 unknown_commands=0
2026-12-03 20:44:28 UTC  DONE  all conditions hold
2026-12-03 20:47:10 UTC  DONE  all conditions hold
```
