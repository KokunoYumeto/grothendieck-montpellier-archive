# How the run worked: Q91_11_91_077

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_11_91_077

Page: cote 91, scan 77. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 2 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:49:31 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=18
2026-12-02 12:51:14 UTC  CROP  P03 P03_c01.jpg scan_box=1367,214,1789,330 size=700x192
2026-12-02 12:51:15 UTC  CROP  P05 P05_c01.jpg scan_box=484,399,621,482 size=700x424
2026-12-02 12:51:15 UTC  CROP  P09 P09_c01.jpg scan_box=618,963,834,1027 size=700x207
2026-12-02 12:51:15 UTC  CROP  P10 P10_c01.jpg scan_box=999,897,1313,972 size=700x167
2026-12-02 12:51:15 UTC  CROP  P12 P12_c01.jpg scan_box=658,1247,971,1333 size=700x192
2026-12-02 12:51:16 UTC  CROP  P15 P15_c01.jpg scan_box=574,1463,653,1516 size=700x470
2026-12-02 12:51:16 UTC  CROP  P16 P16_c01.jpg scan_box=471,1665,956,1843 size=700x257
2026-12-02 12:51:16 UTC  CROP  P16 P16_c02.jpg scan_box=1125,1666,1508,1860 size=700x355
2026-12-02 12:51:16 UTC  CROP  P17 P17_c01.jpg scan_box=503,1988,835,2090 size=700x215
2026-12-02 12:51:17 UTC  CROP  P19 P19_c01.jpg scan_box=381,2089,1038,2216 size=700x135 on=G05
2026-12-02 12:51:17 UTC  CROP  P19 P19_c02.jpg scan_box=1021,2096,1735,2219 size=700x121 on=G05
2026-12-02 12:53:18 UTC  CROP  P17 P17_c02.jpg scan_box=588,2009,710,2088 size=700x453
2026-12-02 12:53:18 UTC  CROP  P19 P19_c03.jpg scan_box=1255,2098,1893,2230 size=700x145 on=page.jpg
2026-12-02 12:53:44 UTC  READINGS  places=9 letters=17 seen_sha256=a25b55e5026390efe337aa2e3958bffe52b24cf52c9ed14ceb9c4d2a4436a266
2026-12-02 12:57:23 UTC  APPLY  places=9 changed=6 page_sha256=ca5f40d73ee61e20a3ad9d270e0bd745d8c4ccf5eab358a7c210fae6fd7a0378 answers_sha256=7baf6f1d7895497ae93fcaf4fb96f1b94f865fc8dbc6a24a4cb06a8d0d187e68 unknown_commands=0
2026-12-02 12:57:23 UTC  DONE  all conditions hold
2026-12-02 12:57:56 UTC  DONE  all conditions hold
2026-12-02 12:59:41 UTC  APPLY  places=9 changed=6 page_sha256=ca5f40d73ee61e20a3ad9d270e0bd745d8c4ccf5eab358a7c210fae6fd7a0378 answers_sha256=df231bd9a785187e7b85c90ea43c0aff44b009978cf53cc3c4e7d727b1451b3e unknown_commands=0
2026-12-02 12:59:41 UTC  DONE  all conditions hold
2026-12-02 13:00:31 UTC  DONE  all conditions hold
```
