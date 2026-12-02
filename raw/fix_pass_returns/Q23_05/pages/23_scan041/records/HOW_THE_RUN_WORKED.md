# How the run worked: Q23_05_23_041

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q23_05_23_041

Page: cote 23, scan 41. Written by tools/done.py from out/progress.log, 2026-12-02 19:37:49 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 3 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 5 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:25:10 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=11
2026-12-02 19:26:02 UTC  CROP  P02 P02_c01.jpg scan_box=483,67,601,175 size=700x641
2026-12-02 19:26:02 UTC  CROP  P03 P03_c01.jpg scan_box=1248,73,1463,186 size=700x368
2026-12-02 19:26:03 UTC  CROP  P05 P05_c01.jpg scan_box=1605,203,1721,306 size=700x622
2026-12-02 19:26:03 UTC  CROP  P06 P06_c01.jpg scan_box=1070,408,1455,501 size=700x169
2026-12-02 19:26:04 UTC  CROP  P07 P07_c01.jpg scan_box=238,528,341,657 size=559x700
2026-12-02 19:26:05 UTC  CROP  P08 P08_c01.jpg scan_box=1018,521,1652,638 size=700x129
2026-12-02 19:26:05 UTC  CROP  P09 P09_c01.jpg scan_box=1553,513,1721,583 size=700x292
2026-12-02 19:26:06 UTC  CROP  P10 P10_c01.jpg scan_box=93,623,687,1057 size=700x511
2026-12-02 19:26:06 UTC  CROP  P11 P11_c01.jpg scan_box=790,800,1493,979 size=700x178
2026-12-02 19:26:07 UTC  CROP  P11 P11_c02.jpg scan_box=856,1101,1544,1293 size=700x195
2026-12-02 19:26:35 UTC  CROP  P10 P10_c02.jpg scan_box=127,973,651,1051 size=700x104
2026-12-02 19:26:36 UTC  CROP  P11 P11_c03.jpg scan_box=864,994,1171,1082 size=700x201
2026-12-02 19:27:18 UTC  READINGS  places=10 letters=20 seen_sha256=331db646dfdc2e048065dfb03c2058ab485b59a9a7726c28546108fea9a25e2f
2026-12-02 19:29:30 UTC  APPLY  places=10 changed=4 page_sha256=ba1119080fd1e793c0cf77d9d6f1271dd90b3fb4b8990c079319a427dc523e16 answers_sha256=0b1a50076455b18a41bd19107143a2d3053b8126bead0c429667fc6071b15c7d unknown_commands=0
2026-12-02 19:29:30 UTC  DONE  all conditions hold
2026-12-02 19:37:49 UTC  DONE  all conditions hold
```
