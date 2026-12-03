# How the run worked: Q64_24_64_079

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q64_24_64_079

Page: cote 64, scan 79. Written by tools/done.py from out/progress.log, 2026-12-03 15:32:54 UTC.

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
| a letter | 2 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 3 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 1 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:29:28 UTC  PLACES  places=8 pictures=5 his=0 placed_by_map=19
2026-12-03 15:30:22 UTC  CROP  P04 P04_c01.jpg scan_box=1574,291,1661,356 size=700x523
2026-12-03 15:30:23 UTC  CROP  P05 P05_c01.jpg scan_box=520,387,675,457 size=700x316
2026-12-03 15:30:23 UTC  CROP  P08 P08_c01.jpg scan_box=1315,592,1660,687 size=700x193
2026-12-03 15:30:23 UTC  CROP  P08 P08_c02.jpg scan_box=726,702,997,793 size=700x235
2026-12-03 15:30:24 UTC  CROP  P08 P08_c03.jpg scan_box=855,812,1503,907 size=700x103
2026-12-03 15:30:24 UTC  CROP  P11 P11_c01.jpg scan_box=235,1513,319,1628 size=511x700
2026-12-03 15:30:24 UTC  CROP  P13 P13_c01.jpg scan_box=212,1622,440,1707 size=700x261
2026-12-03 15:30:25 UTC  CROP  P15 P15_c01.jpg scan_box=1074,1558,1341,1628 size=700x184
2026-12-03 15:30:25 UTC  CROP  P17 P17_c01.jpg scan_box=230,1839,402,1903 size=700x260
2026-12-03 15:30:35 UTC  CROP  P19 P19_c01.jpg scan_box=1068,2020,1663,2212 size=700x226 on=page.jpg
2026-12-03 15:31:27 UTC  READINGS  places=8 letters=15 seen_sha256=a64afcb9d96c7c4fb3134c9ecf4fcab7a95b668bb5467bf04902f881cf539bda
2026-12-03 15:32:53 UTC  APPLY  places=8 changed=1 page_sha256=5082d816410bbfab80c695525bb007a9773d01a129ab83099811d9e684b7eb39 answers_sha256=3df7d7103bd8e7c6a4b30226d6fba464b0ad4d081fbcbe92c2826ad0895712dd unknown_commands=0
2026-12-03 15:32:54 UTC  DONE  all conditions hold
```
