# How the run worked: Q157x5_08_157-5_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_08_157-5_042

Page: cote 157-5, scan 42. Written by tools/done.py from out/progress.log, 2026-12-03 18:37:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 9 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:25:21 UTC  PLACES  places=7 pictures=4 his=0 placed_by_map=17
2026-12-03 18:26:03 UTC  CROP  P04 P04_c01.jpg scan_box=942,174,1066,251 size=700x435
2026-12-03 18:26:03 UTC  CROP  P06 P06_c01.jpg scan_box=1569,138,1665,222 size=700x612
2026-12-03 18:26:03 UTC  CROP  P07 P07_c01.jpg scan_box=806,289,868,361 size=603x700
2026-12-03 18:26:03 UTC  CROP  P10 P10_c01.jpg scan_box=234,458,568,573 size=700x241 on=G02
2026-12-03 18:26:03 UTC  CROP  P12 P12_c01.jpg scan_box=982,388,1346,461 size=700x140 on=G02
2026-12-03 18:26:04 UTC  CROP  P12 P12_c02.jpg scan_box=1283,382,1635,459 size=700x153 on=G02
2026-12-03 18:26:04 UTC  CROP  P16 P16_c01.jpg scan_box=1315,1391,1507,1472 size=700x295
2026-12-03 18:26:04 UTC  CROP  P17 P17_c01.jpg scan_box=500,1636,712,1714 size=700x258
2026-12-03 18:27:18 UTC  CROP  P06 P06_c02.jpg scan_box=1459,92,1665,222 size=700x442
2026-12-03 18:27:59 UTC  READINGS  places=7 letters=7 seen_sha256=149b11f97b3aca67ca23e7f222c27d848f1c1b24709519c2e011202c10969ce7
2026-12-03 18:29:39 UTC  APPLY  places=7 changed=6 page_sha256=8d826abd841a5a0f3ce68cba2fb3925bed71b959d95403b4f52d7df5da7425f8 answers_sha256=fb5f1e268dc20b37a64edb9419f6969660caba77d5cca71824ec30189f14e3de unknown_commands=0
2026-12-03 18:29:40 UTC  DONE  all conditions hold
2026-12-03 18:37:20 UTC  DONE  all conditions hold
```
