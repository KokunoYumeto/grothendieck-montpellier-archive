# How the run worked: Q122_01_122_009

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q122_01_122_009

Page: cote 122, scan 9. Written by tools/done.py from out/progress.log, 2026-12-02 13:39:36 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:16:31 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=10
2026-12-02 13:17:25 UTC  CROP  P01 P01_c01.jpg scan_box=261,98,487,171 size=700x226
2026-12-02 13:17:25 UTC  CROP  P02 P02_c01.jpg scan_box=777,182,1009,251 size=700x208
2026-12-02 13:17:26 UTC  CROP  P03 P03_c01.jpg scan_box=315,279,455,370 size=700x455
2026-12-02 13:17:26 UTC  CROP  P03 P03_c02.jpg scan_box=316,369,464,506 size=700x648
2026-12-02 13:17:26 UTC  CROP  P03 P03_c03.jpg scan_box=831,333,1025,481 size=700x534
2026-12-02 13:17:26 UTC  CROP  P05 P05_c01.jpg scan_box=507,721,612,777 size=700x373
2026-12-02 13:17:26 UTC  CROP  P07 P07_c01.jpg scan_box=1100,699,1270,768 size=700x284
2026-12-02 13:17:27 UTC  CROP  P08 P08_c01.jpg scan_box=72,808,418,1128 size=700x647 on=page.jpg
2026-12-02 13:17:27 UTC  CROP  P09 P09_c01.jpg scan_box=861,782,1184,879 size=700x210
2026-12-02 13:17:27 UTC  CROP  P09 P09_c02.jpg scan_box=916,869,1154,987 size=700x347
2026-12-02 13:17:27 UTC  CROP  P10 P10_c01.jpg scan_box=1432,1012,1619,1081 size=700x258
2026-12-02 13:17:27 UTC  CROP  P11 P11_c01.jpg scan_box=544,1359,841,1427 size=700x160
2026-12-02 13:17:27 UTC  CROP  P12 P12_c01.jpg scan_box=144,379,273,475 size=700x521 on=G01
2026-12-02 13:18:44 UTC  READINGS  places=10 letters=19 seen_sha256=1a6cc53e37cef02c18c3fbd9cdfe0a2544b3b07d760aacb4efc0a4b966ed2f5d
2026-12-02 13:19:59 UTC  CROP  P11 P11_c02.jpg scan_box=456,1221,853,1311 size=700x159
2026-12-02 13:21:29 UTC  APPLY  places=10 changed=5 page_sha256=1813a64b7f6f85741b42ee27f0eb433d3b6a244ce844a253258a012efc1eba96 answers_sha256=cc6c665b3587d709f879cb1a24537a89385d7e19d1e4c052837c8019b1a07508 unknown_commands=0
2026-12-02 13:21:29 UTC  DONE  all conditions hold
2026-12-02 13:39:36 UTC  DONE  all conditions hold
```
