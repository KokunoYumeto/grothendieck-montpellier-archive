# How the run worked: Q52_03_52_014

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q52_03_52_014

Page: cote 52, scan 14. Written by tools/done.py from out/progress.log, 2026-12-02 12:59:55 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 18 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 3 |
| open | 9 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| PLAIN | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |
| low | 1 |
| medium | 8 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:34:46 UTC  PLACES  places=16 pictures=7 his=0 placed_by_map=20
2026-12-02 12:38:28 UTC  CROP  P01 P01_c01.jpg scan_box=283,266,600,378 size=700x247
2026-12-02 12:38:28 UTC  CROP  P01 P01_c02.jpg scan_box=786,252,1181,367 size=700x204
2026-12-02 12:38:28 UTC  CROP  P04 P04_c01.jpg scan_box=1334,460,1542,539 size=700x266
2026-12-02 12:38:28 UTC  CROP  P05 P05_c01.jpg scan_box=337,571,671,654 size=700x174
2026-12-02 12:38:29 UTC  CROP  P06 P06_c01.jpg scan_box=1339,563,1444,684 size=607x700
2026-12-02 12:38:29 UTC  CROP  P07 P07_c01.jpg scan_box=715,634,925,731 size=700x323
2026-12-02 12:38:29 UTC  CROP  P09 P09_c01.jpg scan_box=941,864,1220,938 size=700x186
2026-12-02 12:38:29 UTC  CROP  P10 P10_c01.jpg scan_box=985,1129,1255,1248 size=700x309
2026-12-02 12:38:29 UTC  CROP  P11 P11_c01.jpg scan_box=401,1424,662,1520 size=700x257
2026-12-02 12:38:30 UTC  CROP  P15 P15_c01.jpg scan_box=1466,1541,1630,1626 size=700x363
2026-12-02 12:38:30 UTC  CROP  P16 P16_c01.jpg scan_box=525,1737,745,1831 size=700x299
2026-12-02 12:38:30 UTC  CROP  P17 P17_c01.jpg scan_box=778,1734,1047,1832 size=700x255
2026-12-02 12:38:30 UTC  CROP  P18 P18_c01.jpg scan_box=991,1832,1263,1906 size=700x190
2026-12-02 12:38:31 UTC  CROP  P19 P19_c01.jpg scan_box=424,1943,757,2045 size=700x214
2026-12-02 12:38:31 UTC  CROP  P21 P21_c01.jpg scan_box=15,1164,309,1567 size=511x700 on=page.jpg
2026-12-02 12:38:31 UTC  CROP  P22 P22_c01.jpg scan_box=11,589,358,936 size=700x700 on=page.jpg
2026-12-02 12:38:31 UTC  CROP  P22 P22_c02.jpg scan_box=11,848,370,1202 size=700x690 on=page.jpg
2026-12-02 12:42:48 UTC  CROP  P02 P02_c01.jpg scan_box=334,457,565,558 size=700x306
2026-12-02 12:44:58 UTC  READINGS  places=16 letters=32 seen_sha256=859d6f29efaf9a66a49fed0dcbb743a96c777b310a7e7599893a6d7a947549a0
2026-12-02 12:53:26 UTC  CROP  P20 P20_c01.jpg scan_box=1259,1911,1500,2009 size=700x285 on=G06
2026-12-02 12:57:12 UTC  APPLY  places=16 changed=10 page_sha256=829a974a3fe0af37c7e0cb4b41a6ce35590b552fc197ba6927a4f3e0a002b4a8 answers_sha256=b14056d49a85020bad46df811197007bc34a015d3771b57f7f9af86d43735b6c unknown_commands=1
2026-12-02 12:57:12 UTC  DONE  all conditions hold
2026-12-02 12:58:38 UTC  APPLY  places=16 changed=10 page_sha256=f8e656c3f5f1af1ab87ae3e29d3a603a132465c60d8f091f3ca527d3a64cb36f answers_sha256=b14056d49a85020bad46df811197007bc34a015d3771b57f7f9af86d43735b6c unknown_commands=0
2026-12-02 12:58:38 UTC  DONE  all conditions hold
2026-12-02 12:59:55 UTC  DONE  all conditions hold
```
