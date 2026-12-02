# How the run worked: Q133_03_133_022

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_03_133_022

Page: cote 133, scan 22. Written by tools/done.py from out/progress.log, 2026-12-02 13:26:18 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 1 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:41:48 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=13
2026-12-02 12:43:08 UTC  CROP  P01 P01_c01.jpg scan_box=505,160,669,234 size=700x316
2026-12-02 12:43:08 UTC  CROP  P01 P01_c02.jpg scan_box=1457,149,1689,229 size=700x241
2026-12-02 12:43:09 UTC  CROP  P02 P02_c01.jpg scan_box=1173,230,1370,303 size=700x259
2026-12-02 12:43:09 UTC  CROP  P03 P03_c01.jpg scan_box=329,286,761,342 size=700x91
2026-12-02 12:43:09 UTC  CROP  P04 P04_c01.jpg scan_box=719,364,906,439 size=700x281
2026-12-02 12:43:09 UTC  CROP  P05 P05_c01.jpg scan_box=742,498,1144,610 size=700x195
2026-12-02 12:43:09 UTC  CROP  P07 P07_c01.jpg scan_box=436,881,547,944 size=700x397
2026-12-02 12:43:09 UTC  CROP  P12 P12_c01.jpg scan_box=649,1266,1148,1436 size=700x238
2026-12-02 12:43:10 UTC  CROP  P12 P12_c02.jpg scan_box=986,1433,1298,1531 size=700x220
2026-12-02 12:43:10 UTC  CROP  P13 P13_c01.jpg scan_box=1098,1883,1637,2091 size=700x270 on=page.jpg
2026-12-02 12:43:10 UTC  CROP  P14 P14_c01.jpg scan_box=11,2287,96,2351 size=700x527
2026-12-02 12:44:47 UTC  READINGS  places=9 letters=17 seen_sha256=017c367bcf97664d52158a2c546ca71a076aa2583779a6b316dfc8caa3abfa6b
2026-12-02 12:45:58 UTC  CROP  P14 P14_c02.jpg scan_box=1519,146,1689,234 size=700x362 on=G01
2026-12-02 12:47:45 UTC  APPLY  places=9 changed=3 page_sha256=cfa89b58d6cea90c7085d1797845e19e12d5c32ef224bdd21f698179b06e37bf answers_sha256=0758c60e1190937c0a3cb41b88962284d53447a442079dd518b25704bf2165bc unknown_commands=1
2026-12-02 12:47:45 UTC  DONE  all conditions hold
2026-12-02 12:49:38 UTC  APPLY  places=9 changed=3 page_sha256=7d92cfcfacf1645f574f8d497a135e1e31867b335dfb0815ffbce00ee6bbb902 answers_sha256=fab44accf82e73733e446368187c268987254f6e98949496ea17490273787aed unknown_commands=0
2026-12-02 12:49:38 UTC  DONE  all conditions hold
2026-12-02 13:22:22 UTC  DONE  all conditions hold
2026-12-02 13:26:18 UTC  DONE  all conditions hold
```
