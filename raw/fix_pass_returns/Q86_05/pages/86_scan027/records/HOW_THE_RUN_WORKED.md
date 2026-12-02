# How the run worked: Q86_05_86_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q86_05_86_027

Page: cote 86, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 12:23:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 3 |
| SKELETON | 1 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 7 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:43 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=17
2026-12-02 11:49:42 UTC  CROP  P02 P02_c01.jpg scan_box=650,44,1055,165 size=700x209
2026-12-02 11:49:42 UTC  CROP  P03 P03_c01.jpg scan_box=756,492,853,582 size=700x649
2026-12-02 11:49:42 UTC  CROP  P05 P05_c01.jpg scan_box=1315,675,1411,739 size=700x467
2026-12-02 11:49:42 UTC  CROP  P06 P06_c01.jpg scan_box=843,793,956,871 size=700x483
2026-12-02 11:49:43 UTC  CROP  P07 P07_c01.jpg scan_box=1190,783,1408,867 size=700x270
2026-12-02 11:49:43 UTC  CROP  P08 P08_c01.jpg scan_box=339,874,468,973 size=700x537
2026-12-02 11:49:43 UTC  CROP  P09 P09_c01.jpg scan_box=796,969,910,1067 size=700x602
2026-12-02 11:49:43 UTC  CROP  P10 P10_c01.jpg scan_box=533,1205,889,1294 size=700x175
2026-12-02 11:49:43 UTC  CROP  P11 P11_c01.jpg scan_box=1229,1172,1333,1268 size=700x646
2026-12-02 11:49:44 UTC  CROP  P12 P12_c01.jpg scan_box=963,1324,1071,1385 size=700x395
2026-12-02 11:49:44 UTC  CROP  P13 P13_c01.jpg scan_box=562,1566,821,1674 size=700x292
2026-12-02 11:49:44 UTC  CROP  P13 P13_c02.jpg scan_box=825,1564,1165,1657 size=700x191
2026-12-02 11:49:44 UTC  CROP  P15 P15_c01.jpg scan_box=282,1981,706,2092 size=700x183
2026-12-02 11:49:44 UTC  CROP  P16 P16_c01.jpg scan_box=1262,1960,1368,2036 size=700x502
2026-12-02 11:49:44 UTC  CROP  P17 P17_c01.jpg scan_box=652,2262,885,2343 size=700x243
2026-12-02 11:49:45 UTC  CROP  P17 P17_c02.jpg scan_box=903,2247,1278,2326 size=700x147
2026-12-02 11:51:43 UTC  READINGS  places=14 letters=27 seen_sha256=877aaebc83384cb6c87702bc8bd11b03cc293c0b67aee917fa7a18125f2173b3
2026-12-02 11:54:00 UTC  APPLY  places=14 changed=8 page_sha256=aa711d4d6ae80ad6bd0780af626dfa4dca093990cd9a240fb31ad36fd3686294 answers_sha256=c98672475dc0233c4801496910fc3974a5c14736032aeee2b6b5d2cf148618b9 unknown_commands=0
2026-12-02 11:54:00 UTC  DONE  all conditions hold
2026-12-02 12:23:19 UTC  DONE  all conditions hold
```
