# How the run worked: Q85_19_85_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q85_19_85_081

Page: cote 85, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 8 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:35:21 UTC  PLACES  places=8 pictures=3 his=0 placed_by_map=18
2026-12-02 11:36:42 UTC  CROP  P03 P03_c01.jpg scan_box=1221,155,1275,231 size=497x700
2026-12-02 11:36:42 UTC  CROP  P05 P05_c01.jpg scan_box=1045,248,1222,311 size=700x249
2026-12-02 11:36:42 UTC  CROP  P06 P06_c01.jpg scan_box=929,409,1060,474 size=700x347
2026-12-02 11:36:42 UTC  CROP  P08 P08_c01.jpg scan_box=726,606,947,692 size=700x272
2026-12-02 11:36:42 UTC  CROP  P09 P09_c01.jpg scan_box=241,786,398,873 size=700x388
2026-12-02 11:36:43 UTC  CROP  P14 P14_c01.jpg scan_box=509,977,775,1068 size=700x239
2026-12-02 11:36:43 UTC  CROP  P15 P15_c01.jpg scan_box=854,1069,1011,1162 size=700x415
2026-12-02 11:36:43 UTC  CROP  P17 P17_c01.jpg scan_box=616,1170,719,1268 size=700x666
2026-12-02 11:39:06 UTC  READINGS  places=8 letters=15 seen_sha256=6215ab667854328a1232e2bdc1cd5b02d180f43386a0fe671dc8db0b9b6fcba0
2026-12-02 11:40:17 UTC  CROP  P15 P15_c02.jpg scan_box=958,1058,1043,1152 size=633x700
2026-12-02 11:40:17 UTC  CROP  P17 P17_c02.jpg scan_box=866,1171,958,1260 size=700x677
2026-12-02 11:40:18 UTC  CROP  X01 X01_c01.jpg scan_box=1320,891,1390,979 size=557x700 on=G03
2026-12-02 11:42:31 UTC  APPLY  places=8 changed=8 page_sha256=a7ff8c4025095fb7af8cbbef50af654d306cc33b58dfe2c5efa21cfd7d936216 answers_sha256=c69618cdbd9a966c1412c42b5ffc0f39b92e2bfec8b9fb88e365da1457c9fc5a unknown_commands=0
2026-12-02 11:42:31 UTC  DONE  all conditions hold
2026-12-02 12:07:28 UTC  DONE  all conditions hold
```
