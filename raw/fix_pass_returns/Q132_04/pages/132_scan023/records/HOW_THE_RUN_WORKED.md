# How the run worked: Q132_04_132_023

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_04_132_023

Page: cote 132, scan 23. Written by tools/done.py from out/progress.log, 2026-12-02 09:19:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 3 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 11 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:00:53 UTC  PLACES  places=14 pictures=4 his=0 placed_by_map=23
2026-12-02 09:01:50 UTC  CROP  P01 P01_c01.jpg scan_box=96,18,176,119 size=554x700
2026-12-02 09:01:50 UTC  CROP  P03 P03_c01.jpg scan_box=582,307,823,402 size=700x276
2026-12-02 09:01:50 UTC  CROP  P04 P04_c01.jpg scan_box=116,395,249,654 size=359x700
2026-12-02 09:01:51 UTC  CROP  P04 P04_c02.jpg scan_box=491,477,560,570 size=519x700
2026-12-02 09:01:51 UTC  CROP  P08 P08_c01.jpg scan_box=1036,774,1600,880 size=700x132
2026-12-02 09:01:51 UTC  CROP  P09 P09_c01.jpg scan_box=548,941,657,1037 size=700x617
2026-12-02 09:01:51 UTC  CROP  P09 P09_c02.jpg scan_box=1020,963,1166,1131 size=608x700
2026-12-02 09:01:51 UTC  CROP  P10 P10_c01.jpg scan_box=1075,1273,1215,1348 size=700x375 on=G03
2026-12-02 09:01:52 UTC  CROP  P14 P14_c01.jpg scan_box=180,1483,278,1713 size=298x700
2026-12-02 09:01:52 UTC  CROP  P14 P14_c02.jpg scan_box=675,1547,740,1638 size=500x700
2026-12-02 09:01:52 UTC  CROP  P15 P15_c01.jpg scan_box=914,1766,1164,1992 size=700x633
2026-12-02 09:01:52 UTC  CROP  P16 P16_c01.jpg scan_box=1240,1783,1565,1856 size=700x157
2026-12-02 09:01:52 UTC  CROP  P17 P17_c01.jpg scan_box=215,2110,345,2162 size=700x280
2026-12-02 09:01:53 UTC  CROP  P19 P19_c01.jpg scan_box=354,2229,432,2285 size=700x503
2026-12-02 09:01:53 UTC  CROP  P21 P21_c01.jpg scan_box=1008,2226,1135,2283 size=700x314
2026-12-02 09:01:53 UTC  CROP  P22 P22_c01.jpg scan_box=1171,2206,1300,2272 size=700x358
2026-12-02 09:01:53 UTC  CROP  P23 P23_c01.jpg scan_box=870,2269,1136,2339 size=700x184
2026-12-02 09:02:52 UTC  READINGS  places=14 letters=28 seen_sha256=d35b0b34dce3706669402755b8b7a5892c276160c1b26ff0f961af6eb15c2fcf
2026-12-02 09:04:28 UTC  CROP  P09 P09_c03.jpg scan_box=140,957,266,1243 size=308x700
2026-12-02 09:04:28 UTC  CROP  P14 P14_c03.jpg scan_box=509,1639,854,1696 size=700x116
2026-12-02 09:04:28 UTC  CROP  P14 P14_c04.jpg scan_box=966,1634,1241,1708 size=700x188
2026-12-02 09:04:28 UTC  CROP  P03 P03_c02.jpg scan_box=809,325,1008,394 size=700x243
2026-12-02 09:11:33 UTC  APPLY  places=14 changed=7 page_sha256=5f289e9ae05a76384a61604820454ebcd27321236c0ef61bdd6c43cc6c2db070 answers_sha256=061affd4be0ad58e51fc0edd728281becce804477ff96ed848a1d8b622d586b4 unknown_commands=0
2026-12-02 09:11:33 UTC  DONE  all conditions hold
2026-12-02 09:19:53 UTC  DONE  all conditions hold
```
