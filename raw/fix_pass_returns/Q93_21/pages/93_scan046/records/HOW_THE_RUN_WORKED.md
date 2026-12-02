# How the run worked: Q93_21_93_046

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_21_93_046

Page: cote 93, scan 46. Written by tools/done.py from out/progress.log, 2026-12-02 14:19:21 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 4 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 4 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 7 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:49:51 UTC  PLACES  places=10 pictures=6 his=0 placed_by_map=24
2026-12-02 13:50:59 UTC  CROP  P02 P02_c01.jpg scan_box=601,260,689,354 size=655x700
2026-12-02 13:50:59 UTC  CROP  P02 P02_c02.jpg scan_box=696,281,935,342 size=700x179
2026-12-02 13:50:59 UTC  CROP  P03 P03_c01.jpg scan_box=422,421,515,489 size=700x512
2026-12-02 13:50:59 UTC  CROP  P04 P04_c01.jpg scan_box=791,488,895,554 size=700x444
2026-12-02 13:50:59 UTC  CROP  P05 P05_c01.jpg scan_box=806,548,1243,615 size=700x107
2026-12-02 13:50:59 UTC  CROP  P06 P06_c01.jpg scan_box=1157,538,1311,608 size=700x318
2026-12-02 13:51:00 UTC  CROP  P08 P08_c01.jpg scan_box=798,856,925,932 size=700x419
2026-12-02 13:51:00 UTC  CROP  P13 P13_c01.jpg scan_box=1309,997,1384,1058 size=700x569
2026-12-02 13:51:00 UTC  CROP  P14 P14_c01.jpg scan_box=428,1042,935,1129 size=700x120
2026-12-02 13:51:00 UTC  CROP  P15 P15_c01.jpg scan_box=1269,1139,1588,1211 size=700x158
2026-12-02 13:51:00 UTC  CROP  P22 P22_c01.jpg scan_box=991,1919,1100,1986 size=700x430
2026-12-02 13:52:39 UTC  READINGS  places=10 letters=18 seen_sha256=169faaedc99a1938585f29bc664a50d9af26eb82194674d77e537d384e73d6ea
2026-12-02 13:54:12 UTC  CROP  X01 X01_c01.jpg scan_box=275,1714,337,1772 size=700x655 on=G06
2026-12-02 13:54:13 UTC  CROP  X02 X02_c01.jpg scan_box=445,1916,527,1985 size=700x589 on=G06
2026-12-02 13:56:17 UTC  APPLY  places=10 changed=8 page_sha256=a87e75c21a42b2c6c4bcdf0b419ddce6a53d26bafbf5fe55254b092bf6ab0fa3 answers_sha256=978b6dcda405efba07418280c7fe9dee417282cb8831861ddd1a4380b80b5933 unknown_commands=0
2026-12-02 13:56:17 UTC  DONE  all conditions hold
2026-12-02 14:19:21 UTC  DONE  all conditions hold
```
