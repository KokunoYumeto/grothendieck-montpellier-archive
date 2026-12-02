# How the run worked: Q87_04_87_020

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q87_04_87_020

Page: cote 87, scan 20. Written by tools/done.py from out/progress.log, 2026-12-02 13:11:07 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:26:29 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=8
2026-12-02 12:27:43 UTC  CROP  P03 P03_c01.jpg scan_box=717,354,914,436 size=700x291
2026-12-02 12:27:44 UTC  CROP  P03 P03_c02.jpg scan_box=1082,369,1416,448 size=700x166
2026-12-02 12:27:44 UTC  CROP  P04 P04_c01.jpg scan_box=648,450,936,579 size=700x314
2026-12-02 12:27:44 UTC  CROP  P06 P06_c01.jpg scan_box=1228,437,1579,597 size=700x319
2026-12-02 12:27:45 UTC  CROP  P07 P07_c01.jpg scan_box=614,597,1235,732 size=700x152
2026-12-02 12:27:45 UTC  CROP  P08 P08_c01.jpg scan_box=772,1182,1134,1372 size=700x367
2026-12-02 12:27:45 UTC  CROP  P08 P08_c02.jpg scan_box=686,1385,921,1494 size=700x325
2026-12-02 12:29:05 UTC  READINGS  places=5 letters=10 seen_sha256=932a471c77bb72920c8c7b134e39a55c8a9aa24b772ba85173e78ab9bcee95e4
2026-12-02 12:30:20 UTC  CROP  P07 P07_c02.jpg scan_box=903,615,1233,725 size=700x233
2026-12-02 12:31:23 UTC  CROP  X01 X01_c01.jpg scan_box=608,603,875,710 size=700x281 on=G02
2026-12-02 12:32:25 UTC  APPLY  places=5 changed=4 page_sha256=d5cabfe05e232676be7156259747e458f35153cb16754e40dfd66637b1ad744c answers_sha256=8e7e59cc9b57239efe050fe1fcd2250af8bf8f550de691075456468118cf2dcd unknown_commands=0
2026-12-02 12:32:25 UTC  DONE  all conditions hold
2026-12-02 13:11:07 UTC  DONE  all conditions hold
```
