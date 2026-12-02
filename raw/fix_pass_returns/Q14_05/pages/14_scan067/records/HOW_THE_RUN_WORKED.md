# How the run worked: Q14_05_14_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_05_14_067

Page: cote 14, scan 67. Written by tools/done.py from out/progress.log, 2026-12-02 12:56:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 14 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

14 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 6 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 1 |
| SENSE | 2 |
| SKELETON | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 12 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 9 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:27:48 UTC  PLACES  places=14 pictures=5 his=0 placed_by_map=18
2026-12-02 12:29:00 UTC  CROP  P01 P01_c01.jpg scan_box=404,98,478,153 size=700x520
2026-12-02 12:29:00 UTC  CROP  P02 P02_c01.jpg scan_box=1451,209,1575,273 size=700x361
2026-12-02 12:29:01 UTC  CROP  P03 P03_c01.jpg scan_box=579,355,886,425 size=700x160
2026-12-02 12:29:01 UTC  CROP  P03 P03_c02.jpg scan_box=962,351,1309,423 size=700x145
2026-12-02 12:29:01 UTC  CROP  P04 P04_c01.jpg scan_box=547,597,690,700 size=700x504
2026-12-02 12:29:02 UTC  CROP  P04 P04_c02.jpg scan_box=1068,579,1189,688 size=700x631
2026-12-02 12:29:02 UTC  CROP  P05 P05_c01.jpg scan_box=1133,759,1297,836 size=700x329
2026-12-02 12:29:02 UTC  CROP  P07 P07_c01.jpg scan_box=687,983,929,1056 size=700x211
2026-12-02 12:29:02 UTC  CROP  P08 P08_c01.jpg scan_box=1242,953,1524,1017 size=700x159 on=G03
2026-12-02 12:29:02 UTC  CROP  P11 P11_c01.jpg scan_box=903,1153,1262,1276 size=700x240
2026-12-02 12:29:02 UTC  CROP  P13 P13_c01.jpg scan_box=269,1475,756,1548 size=700x105
2026-12-02 12:29:03 UTC  CROP  P14 P14_c01.jpg scan_box=815,1634,1131,1717 size=700x184
2026-12-02 12:29:03 UTC  CROP  P15 P15_c01.jpg scan_box=750,1816,1097,1907 size=700x184
2026-12-02 12:29:03 UTC  CROP  P16 P16_c01.jpg scan_box=840,1919,958,1993 size=700x439
2026-12-02 12:29:03 UTC  CROP  P17 P17_c01.jpg scan_box=1287,1913,1672,2042 size=700x235
2026-12-02 12:29:04 UTC  CROP  P18 P18_c01.jpg scan_box=845,2006,1305,2093 size=700x132
2026-12-02 12:30:01 UTC  READINGS  places=14 letters=27 seen_sha256=b7a7a9fff6208609d0d77a80def1d5598f9d3e15b513855432b0d952051c242d
2026-12-02 12:31:43 UTC  CROP  P15 P15_c02.jpg scan_box=834,1847,917,1905 size=700x489
2026-12-02 12:32:47 UTC  APPLY  places=14 changed=9 page_sha256=e99517325fe5457247481cd1d661eb3cda5a680df27afa59ddac8183d0d26094 answers_sha256=3e734acfb24dea467f51cf781fa5d448eee88126e054d2cfd9889e926b4d36da unknown_commands=0
2026-12-02 12:32:47 UTC  DONE  all conditions hold
2026-12-02 12:56:03 UTC  DONE  all conditions hold
```
