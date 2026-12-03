# How the run worked: Q157x2_07_157-2_035

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_07_157-2_035

Page: cote 157-2, scan 35. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:16 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| mine | 9 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:46 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=20
2026-12-03 15:40:53 UTC  CROP  P02 P02_c01.jpg scan_box=681,133,1008,246 size=700x242
2026-12-03 15:40:55 UTC  CROP  P03 P03_c01.jpg scan_box=1446,140,1644,221 size=700x286
2026-12-03 15:40:57 UTC  CROP  P06 P06_c01.jpg scan_box=888,585,1066,654 size=700x271
2026-12-03 15:40:58 UTC  CROP  P09 P09_c01.jpg scan_box=584,736,1022,845 size=700x174
2026-12-03 15:41:00 UTC  CROP  P10 P10_c01.jpg scan_box=363,895,447,972 size=700x642
2026-12-03 15:41:01 UTC  CROP  P12 P12_c01.jpg scan_box=444,1192,678,1329 size=700x410
2026-12-03 15:41:02 UTC  CROP  P13 P13_c01.jpg scan_box=532,1547,706,1646 size=700x398
2026-12-03 15:41:03 UTC  CROP  P14 P14_c01.jpg scan_box=1232,1532,1401,1610 size=700x323
2026-12-03 15:41:05 UTC  CROP  P18 P18_c01.jpg scan_box=532,1864,703,1943 size=700x323
2026-12-03 15:41:06 UTC  CROP  P19 P19_c01.jpg scan_box=491,1934,777,2031 size=700x237 on=G05
2026-12-03 15:41:08 UTC  CROP  P20 P20_c01.jpg scan_box=593,2001,998,2165 size=700x283
2026-12-03 15:41:09 UTC  CROP  P20 P20_c02.jpg scan_box=1084,2000,1562,2106 size=700x155
2026-12-03 15:41:10 UTC  CROP  P20 P20_c03.jpg scan_box=1193,2081,1569,2209 size=700x238
2026-12-03 15:41:11 UTC  CROP  P20 P20_c04.jpg scan_box=977,2208,1644,2307 size=700x104
2026-12-03 15:43:03 UTC  READINGS  places=11 letters=11 seen_sha256=81f4d856dd08179d60dc7cc9b36fe9b1e2f3929eed78649b8750f1e41a9dd729
2026-12-03 15:45:06 UTC  CROP  P12 P12_c02.jpg scan_box=670,1183,998,1305 size=700x260
2026-12-03 15:45:56 UTC  APPLY  places=11 changed=10 page_sha256=ef6cd33b2b916b53e0b2e6634cc1a7cb2f1b32d0c5b8d2983dded47b845383e8 answers_sha256=b3cd893af7270c0fb0976ab6afce7b3598d3f07a05fc507caf8156855c6f97aa unknown_commands=0
2026-12-03 15:45:57 UTC  DONE  all conditions hold
2026-12-03 16:00:16 UTC  DONE  all conditions hold
```
