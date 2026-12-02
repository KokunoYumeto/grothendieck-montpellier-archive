# How the run worked: Q14_08_14_013

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_08_14_013

Page: cote 14, scan 13. Written by tools/done.py from out/progress.log, 2026-12-02 09:54:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 12 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

12 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 1 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SKELETON | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 7 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:24:04 UTC  PLACES  places=12 pictures=4 his=0 placed_by_map=19
2026-12-02 09:25:30 UTC  CROP  P01 P01_c01.jpg scan_box=378,199,1029,297 size=700x105
2026-12-02 09:25:30 UTC  CROP  P02 P02_c01.jpg scan_box=242,436,668,521 size=700x140
2026-12-02 09:25:30 UTC  CROP  P03 P03_c01.jpg scan_box=661,436,977,527 size=700x202
2026-12-02 09:25:30 UTC  CROP  P06 P06_c01.jpg scan_box=853,692,1065,775 size=700x274
2026-12-02 09:25:30 UTC  CROP  P08 P08_c01.jpg scan_box=249,982,857,1079 size=700x112
2026-12-02 09:25:30 UTC  CROP  P09 P09_c01.jpg scan_box=1072,975,1384,1094 size=700x267
2026-12-02 09:25:31 UTC  CROP  P11 P11_c01.jpg scan_box=685,1163,1027,1303 size=700x287
2026-12-02 09:25:31 UTC  CROP  P12 P12_c01.jpg scan_box=1119,1151,1561,1255 size=700x165
2026-12-02 09:25:31 UTC  CROP  P13 P13_c01.jpg scan_box=581,1322,893,1404 size=700x184
2026-12-02 09:25:32 UTC  CROP  P15 P15_c01.jpg scan_box=1193,1380,1287,1475 size=693x700
2026-12-02 09:25:33 UTC  CROP  P17 P17_c01.jpg scan_box=1282,1422,1515,1493 size=700x213
2026-12-02 09:25:34 UTC  CROP  P19 P19_c01.jpg scan_box=1022,1995,1655,2093 size=700x108
2026-12-02 09:26:59 UTC  READINGS  places=12 letters=23 seen_sha256=9601d013fea04099206765c9dd19d8808c84effcf1dbd2d338ba9ec550a2b316
2026-12-02 09:29:25 UTC  APPLY  places=12 changed=5 page_sha256=bc2cbf5aec38cc5b9d418ba1930e79fd6c52d69ac9944e7e556c7e4fbfcba519 answers_sha256=67481d66e194f97ffefff5f9cd96973731aef80be892b7911b7b4e77ef627393 unknown_commands=0
2026-12-02 09:29:25 UTC  DONE  all conditions hold
2026-12-02 09:49:05 UTC  APPLY  places=12 changed=5 page_sha256=dd68e7e13855ad77ec45740e73c46dee027f8e8ee9d156f579ffd71ffe2576c0 answers_sha256=bd98d12bf7a2858ca3e9b2b487ed89729043af67003c831b986d666fb2d44c19 unknown_commands=0
2026-12-02 09:49:05 UTC  DONE  all conditions hold
2026-12-02 09:54:57 UTC  DONE  all conditions hold
```
