# How the run worked: Q29_12_29_068

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q29_12_29_068

Page: cote 29, scan 68. Written by tools/done.py from out/progress.log, 2026-12-03 15:17:52 UTC.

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
| a letter | 4 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:12:47 UTC  PLACES  places=8 pictures=4 his=0 placed_by_map=12
2026-12-03 15:13:48 UTC  CROP  P01 P01_c01.jpg scan_box=517,70,678,152 size=700x357
2026-12-03 15:13:48 UTC  CROP  P04 P04_c01.jpg scan_box=681,355,775,428 size=700x544
2026-12-03 15:13:49 UTC  CROP  P04 P04_c02.jpg scan_box=1156,316,1365,384 size=700x228
2026-12-03 15:13:50 UTC  CROP  P05 P05_c01.jpg scan_box=822,376,1315,436 size=700x85
2026-12-03 15:13:50 UTC  CROP  P07 P07_c01.jpg scan_box=320,574,558,658 size=700x247 on=G02
2026-12-03 15:13:50 UTC  CROP  P08 P08_c01.jpg scan_box=462,672,559,744 size=700x520
2026-12-03 15:13:51 UTC  CROP  P10 P10_c01.jpg scan_box=1407,1140,1518,1215 size=700x473
2026-12-03 15:13:51 UTC  CROP  P11 P11_c01.jpg scan_box=366,1338,871,1417 size=700x110 on=G04
2026-12-03 15:13:51 UTC  CROP  P12 P12_c01.jpg scan_box=378,1522,906,1621 size=700x131
2026-12-03 15:14:28 UTC  CROP  P05 P05_c02.jpg scan_box=1444,330,1669,398 size=700x212
2026-12-03 15:14:50 UTC  READINGS  places=8 letters=16 seen_sha256=91664557676ae89e6d3ef68863eb6c9e52e8b033b166f28d7622771790fc6713
2026-12-03 15:17:52 UTC  APPLY  places=8 changed=3 page_sha256=d508c117b400507f0432cfa4303d15c43883472c2caac478db9217093d40c79d answers_sha256=239fb081ed3a8311bb672de1c4ee512095c15fb49b28be229c6f30d1d94f2067 unknown_commands=0
2026-12-03 15:17:52 UTC  DONE  all conditions hold
```
