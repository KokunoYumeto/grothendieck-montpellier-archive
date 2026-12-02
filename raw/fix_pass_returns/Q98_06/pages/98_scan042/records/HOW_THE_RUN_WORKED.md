# How the run worked: Q98_06_98_042

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q98_06_98_042

Page: cote 98, scan 42. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 20 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 7 |
| mine | 2 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 4 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 8 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:57:34 UTC  PLACES  places=16 pictures=5 his=0 placed_by_map=19
2026-12-02 11:59:29 UTC  CROP  P01 P01_c01.jpg scan_box=619,159,983,238 size=700x152
2026-12-02 11:59:29 UTC  CROP  P02 P02_c01.jpg scan_box=357,427,768,497 size=700x119
2026-12-02 11:59:29 UTC  CROP  P03 P03_c01.jpg scan_box=776,459,1093,547 size=700x194
2026-12-02 11:59:29 UTC  CROP  P04 P04_c01.jpg scan_box=786,511,1217,602 size=700x148
2026-12-02 11:59:30 UTC  CROP  P05 P05_c01.jpg scan_box=599,825,951,920 size=700x189
2026-12-02 11:59:30 UTC  CROP  P05 P05_c02.jpg scan_box=1070,820,1493,937 size=700x194
2026-12-02 11:59:30 UTC  CROP  P06 P06_c01.jpg scan_box=358,1113,476,1195 size=700x486
2026-12-02 11:59:30 UTC  CROP  P07 P07_c01.jpg scan_box=906,1301,1117,1394 size=700x309
2026-12-02 11:59:30 UTC  CROP  P09 P09_c01.jpg scan_box=415,1520,738,1618 size=700x212
2026-12-02 11:59:30 UTC  CROP  P12 P12_c01.jpg scan_box=433,1726,714,1798 size=700x179
2026-12-02 11:59:31 UTC  CROP  P13 P13_c01.jpg scan_box=1203,1666,1657,1805 size=700x214
2026-12-02 11:59:31 UTC  CROP  P14 P14_c01.jpg scan_box=845,1785,1342,1905 size=700x169
2026-12-02 11:59:31 UTC  CROP  P15 P15_c01.jpg scan_box=941,1914,1135,1975 size=700x220 on=G04
2026-12-02 11:59:31 UTC  CROP  P16 P16_c01.jpg scan_box=1120,1859,1376,1964 size=700x287
2026-12-02 11:59:31 UTC  CROP  P16 P16_c02.jpg scan_box=352,1929,744,2081 size=700x271 on=M01
2026-12-02 11:59:31 UTC  CROP  P18 P18_c01.jpg scan_box=594,2064,859,2134 size=700x185
2026-12-02 11:59:32 UTC  CROP  P19 P19_c01.jpg scan_box=1279,2042,1662,2135 size=700x170
2026-12-02 11:59:32 UTC  CROP  P20 P20_c01.jpg scan_box=25,496,514,952 size=700x653
2026-12-02 11:59:32 UTC  CROP  P20 P20_c02.jpg scan_box=25,881,640,1409 size=700x601
2026-12-02 11:59:32 UTC  CROP  P20 P20_c03.jpg scan_box=25,1370,482,1980 size=524x700
2026-12-02 12:01:55 UTC  READINGS  places=16 letters=32 seen_sha256=9b4e31c523089370f31f563001ef60ebf64020df701174328aabf8e257ec8db9
2026-12-02 12:06:05 UTC  APPLY  places=16 changed=8 page_sha256=38b68b022a4a230f6abd10d0f54319f641e621abd5771ff77287e8e8b334649e answers_sha256=1241057d933889fa16cd4b08186c344b04665c7a9f93ba93d34c8563349470af unknown_commands=0
2026-12-02 12:06:06 UTC  DONE  all conditions hold
2026-12-02 12:07:51 UTC  DONE  all conditions hold
```
