# How the run worked: Q12s_02_12_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q12s_02_12_028

Page: cote 12, scan 28. Written by tools/done.py from out/progress.log, 2026-12-02 15:56:04 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 1 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 13 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:50:02 UTC  PLACES  places=9 pictures=8 his=0 placed_by_map=16
2026-12-02 15:51:16 UTC  CROP  P03 P03_c01.jpg scan_box=1257,98,1373,162 size=700x386
2026-12-02 15:51:16 UTC  CROP  P05 P05_c01.jpg scan_box=1165,632,1463,731 size=700x233 on=page.jpg
2026-12-02 15:51:17 UTC  CROP  P07 P07_c01.jpg scan_box=315,1096,435,1181 size=700x496
2026-12-02 15:51:17 UTC  CROP  P11 P11_c01.jpg scan_box=1062,1410,1245,1497 size=700x333
2026-12-02 15:51:17 UTC  CROP  P12 P12_c01.jpg scan_box=262,1534,667,1649 size=700x199 on=page.jpg
2026-12-02 15:51:17 UTC  CROP  P15 P15_c01.jpg scan_box=789,1972,872,2037 size=700x548
2026-12-02 15:51:17 UTC  CROP  P16 P16_c01.jpg scan_box=1061,1974,1175,2038 size=700x393
2026-12-02 15:51:17 UTC  CROP  P18 P18_c01.jpg scan_box=20,1772,407,2118 size=700x626
2026-12-02 15:51:18 UTC  CROP  X01 X01_c01.jpg scan_box=896,394,1026,521 size=700x684 on=G02
2026-12-02 15:51:18 UTC  CROP  X02 X02_c01.jpg scan_box=607,951,1284,1049 size=700x101 on=G04
2026-12-02 15:52:10 UTC  CROP  X02 X02_c02.jpg scan_box=791,972,936,1045 size=700x352 on=G04
2026-12-02 15:52:49 UTC  READINGS  places=9 letters=10 seen_sha256=bfc6190bb1fe354188d8b7f6d252d934f4c37db7aa7ea14446682adea7b9da37
2026-12-02 15:54:33 UTC  CROP  X03 X03_c01.jpg scan_box=616,1535,825,1643 size=700x362 on=G06
2026-12-02 15:54:33 UTC  CROP  X04 X04_c01.jpg scan_box=639,1697,965,1827 size=700x279 on=G06
2026-12-02 15:54:33 UTC  CROP  X05 X05_c01.jpg scan_box=1146,1843,1600,1958 size=700x177 on=page.jpg
2026-12-02 15:54:33 UTC  CROP  X06 X06_c01.jpg scan_box=874,1955,1045,2043 size=700x360 on=G07
2026-12-02 15:56:04 UTC  APPLY  places=9 changed=13 page_sha256=7b7cb2c01a40bfcc619478920706da4c2deefabb752c30c27e9e47f843c9eec9 answers_sha256=7d34f3865026a73548f4ed4e3051bedfe1116bf3a6f9a342c18b81cdadf764b7 unknown_commands=0
2026-12-02 15:56:04 UTC  DONE  all conditions hold
```
