# How the run worked: Q57_23_57_121

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_23_57_121

Page: cote 57, scan 121. Written by tools/done.py from out/progress.log, 2026-12-03 14:24:19 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 3 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 4 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 14:16:50 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=19
2026-12-03 14:18:33 UTC  CROP  P02 P02_c01.jpg scan_box=959,434,1391,575 size=700x228
2026-12-03 14:18:33 UTC  CROP  P03 P03_c01.jpg scan_box=484,617,613,699 size=700x445
2026-12-03 14:18:33 UTC  CROP  P04 P04_c01.jpg scan_box=922,602,1072,722 size=700x560
2026-12-03 14:18:33 UTC  CROP  P06 P06_c01.jpg scan_box=1192,685,1444,777 size=700x256
2026-12-03 14:18:33 UTC  CROP  P06 P06_c02.jpg scan_box=1554,680,1742,774 size=700x350
2026-12-03 14:18:33 UTC  CROP  P11 P11_c01.jpg scan_box=1322,991,1488,1065 size=700x312
2026-12-03 14:18:33 UTC  CROP  P14 P14_c01.jpg scan_box=662,1739,1005,1835 size=700x196
2026-12-03 14:18:34 UTC  CROP  P16 P16_c01.jpg scan_box=728,1848,954,1946 size=700x304
2026-12-03 14:18:34 UTC  CROP  P17 P17_c01.jpg scan_box=1018,1829,1308,1950 size=700x292
2026-12-03 14:18:34 UTC  CROP  P18 P18_c01.jpg scan_box=1327,1871,1485,1925 size=700x239
2026-12-03 14:20:08 UTC  READINGS  places=10 letters=18 seen_sha256=6ab0767adf431a0c4066a51f742436b4e5067d73e0d03dde4e8dd512d28c6e2c
2026-12-03 14:22:33 UTC  CROP  X01 X01_c01.jpg scan_box=347,1375,687,1480 size=700x216 on=G03
2026-12-03 14:22:33 UTC  CROP  X02 X02_c01.jpg scan_box=1163,71,1477,190 size=700x265 on=page.jpg
2026-12-03 14:24:18 UTC  APPLY  places=10 changed=6 page_sha256=edb801eb3080f8d34d2cc7b6e7db11cb4207ccc9d75f04bec873fd00a24f6be8 answers_sha256=803050cd0679656f1bb0fd454c474b8823ab4f81424234435e7d8be872afd509 unknown_commands=0
2026-12-03 14:24:19 UTC  DONE  all conditions hold
```
