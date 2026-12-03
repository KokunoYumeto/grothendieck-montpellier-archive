# How the run worked: Q123_03_123_032

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q123_03_123_032

Page: cote 123, scan 32. Written by tools/done.py from out/progress.log, 2026-12-03 16:02:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| mine | 8 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 7 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 7 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:45:26 UTC  PLACES  places=15 pictures=5 his=0 placed_by_map=30
2026-12-03 15:47:30 UTC  CROP  P01 P01_c01.jpg scan_box=919,238,1077,455 size=510x700
2026-12-03 15:47:30 UTC  CROP  P01 P01_c02.jpg scan_box=737,190,912,241 size=700x204
2026-12-03 15:47:30 UTC  CROP  P02 P02_c01.jpg scan_box=214,491,285,541 size=700x493
2026-12-03 15:47:30 UTC  CROP  P04 P04_c01.jpg scan_box=1033,430,1312,538 size=700x271
2026-12-03 15:47:31 UTC  CROP  P05 P05_c01.jpg scan_box=220,587,753,627 size=700x53
2026-12-03 15:47:31 UTC  CROP  P06 P06_c01.jpg scan_box=440,563,574,604 size=700x214
2026-12-03 15:47:31 UTC  CROP  P07 P07_c01.jpg scan_box=750,671,899,743 size=700x338
2026-12-03 15:47:31 UTC  CROP  P07 P07_c02.jpg scan_box=761,873,958,956 size=700x295
2026-12-03 15:47:32 UTC  CROP  P08 P08_c01.jpg scan_box=217,963,574,1036 size=700x143
2026-12-03 15:47:32 UTC  CROP  P10 P10_c01.jpg scan_box=822,1109,951,1170 size=700x331
2026-12-03 15:47:32 UTC  CROP  P17 P17_c01.jpg scan_box=219,1404,380,1454 size=700x217
2026-12-03 15:47:32 UTC  CROP  P18 P18_c01.jpg scan_box=526,1404,617,1458 size=700x415
2026-12-03 15:47:33 UTC  CROP  P19 P19_c01.jpg scan_box=569,1470,630,1538 size=628x700
2026-12-03 15:47:33 UTC  CROP  P23 P23_c01.jpg scan_box=430,1687,660,1742 size=700x167
2026-12-03 15:47:33 UTC  CROP  P27 P27_c01.jpg scan_box=236,1788,390,1873 size=700x386
2026-12-03 15:47:33 UTC  CROP  P31 P31_c01.jpg scan_box=19,57,130,141 size=700x530 on=page.jpg
2026-12-03 15:47:33 UTC  CROP  P35 P35_c01.jpg scan_box=32,1783,121,1883 size=623x700 on=G04
2026-12-03 15:49:44 UTC  READINGS  places=15 letters=16 seen_sha256=cd72dd6a9dd1c2b74fd1cf9788199b673c54efbec53d77257a80ef4de0e7a199
2026-12-03 15:55:57 UTC  APPLY  places=15 changed=11 page_sha256=e40946934c5a2bd4f7bb921af158e329849e4202fe2cb81327d8999123dc0c01 answers_sha256=1ee421270462eea5823bcd3f397b351acc7b14393c878204ce3bf6027b486877 unknown_commands=0
2026-12-03 15:55:57 UTC  DONE  all conditions hold
2026-12-03 16:02:12 UTC  DONE  all conditions hold
```
