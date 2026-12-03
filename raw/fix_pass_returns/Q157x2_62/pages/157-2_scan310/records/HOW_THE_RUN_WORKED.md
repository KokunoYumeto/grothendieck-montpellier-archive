# How the run worked: Q157x2_62_157-2_310

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_62_157-2_310

Page: cote 157-2, scan 310. Written by tools/done.py from out/progress.log, 2026-12-03 16:24:54 UTC.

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
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 16:02:20 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=17
2026-12-03 16:03:17 UTC  CROP  P01 P01_c01.jpg scan_box=812,288,937,349 size=700x342
2026-12-03 16:03:17 UTC  CROP  P05 P05_c01.jpg scan_box=806,720,988,819 size=700x381
2026-12-03 16:03:17 UTC  CROP  P05 P05_c02.jpg scan_box=1183,686,1389,799 size=700x384
2026-12-03 16:03:17 UTC  CROP  P06 P06_c01.jpg scan_box=1422,786,1636,864 size=700x255
2026-12-03 16:03:18 UTC  CROP  P07 P07_c01.jpg scan_box=238,997,487,1118 size=700x340
2026-12-03 16:03:18 UTC  CROP  P10 P10_c01.jpg scan_box=1555,1150,1651,1217 size=700x489
2026-12-03 16:03:18 UTC  CROP  P10 P10_c02.jpg scan_box=97,1272,250,1340 size=700x311
2026-12-03 16:03:18 UTC  CROP  P12 P12_c01.jpg scan_box=577,1373,740,1459 size=700x369
2026-12-03 16:03:18 UTC  CROP  P13 P13_c01.jpg scan_box=1256,1473,1649,1587 size=700x203
2026-12-03 16:03:19 UTC  CROP  P14 P14_c01.jpg scan_box=1348,1710,1507,1775 size=700x286
2026-12-03 16:04:30 UTC  READINGS  places=8 letters=8 seen_sha256=1e3361197f5c262364a5f9e4ee88d9ff4e928e193969b95d4a18a23e72d7d8de
2026-12-03 16:06:46 UTC  APPLY  places=8 changed=6 page_sha256=1e0029666fa1d48b9b8bd714cc879d7833a11398e05340c57d88446c735df308 answers_sha256=870a64126f978fdb264e71284f8f547796cc21324a713ee6748460acb55faff7 unknown_commands=0
2026-12-03 16:06:46 UTC  DONE  all conditions hold
2026-12-03 16:24:54 UTC  DONE  all conditions hold
```
