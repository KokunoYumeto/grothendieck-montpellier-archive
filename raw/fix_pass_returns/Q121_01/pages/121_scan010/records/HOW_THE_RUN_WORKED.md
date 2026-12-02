# How the run worked: Q121_01_121_010

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q121_01_121_010

Page: cote 121, scan 10. Written by tools/done.py from out/progress.log, 2026-12-02 09:32:14 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 1 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 5 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 6 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:18:24 UTC  PLACES  places=9 pictures=6 his=0 placed_by_map=22
2026-12-02 09:18:59 UTC  CROP  P03 P03_c01.jpg scan_box=428,517,950,618 size=700x135
2026-12-02 09:18:59 UTC  CROP  P08 P08_c01.jpg scan_box=259,745,478,822 size=700x246
2026-12-02 09:18:59 UTC  CROP  P13 P13_c01.jpg scan_box=877,994,1444,1111 size=700x144
2026-12-02 09:18:59 UTC  CROP  P13 P13_c02.jpg scan_box=281,1089,776,1190 size=700x143
2026-12-02 09:19:00 UTC  CROP  P15 P15_c01.jpg scan_box=1124,1202,1349,1275 size=700x227
2026-12-02 09:19:00 UTC  CROP  P16 P16_c01.jpg scan_box=491,1295,730,1377 size=700x240
2026-12-02 09:19:00 UTC  CROP  P17 P17_c01.jpg scan_box=942,1295,1190,1392 size=700x274
2026-12-02 09:19:00 UTC  CROP  P18 P18_c01.jpg scan_box=1079,1248,1643,1323 size=700x93
2026-12-02 09:19:00 UTC  CROP  P19 P19_c01.jpg scan_box=1454,1321,1616,1404 size=700x359
2026-12-02 09:19:00 UTC  CROP  P21 P21_c01.jpg scan_box=295,1474,900,1593 size=700x138
2026-12-02 09:19:32 UTC  CROP  X01 X01_c01.jpg scan_box=283,1310,439,1399 size=700x399 on=G04
2026-12-02 09:19:54 UTC  READINGS  places=9 letters=17 seen_sha256=9dae86de5811f3a6d1672c3d5bcccbce0d496c25d9f5c70ac586322797770eb7
2026-12-02 09:21:03 UTC  CROP  X02 X02_c01.jpg scan_box=627,1075,740,1160 size=700x527 on=G03
2026-12-02 09:21:03 UTC  CROP  X03 X03_c01.jpg scan_box=644,308,945,448 size=700x326 on=page.jpg
2026-12-02 09:22:14 UTC  APPLY  places=9 changed=5 page_sha256=dc037f3612654c0ed103146917451df118e5224ab606b0352363c45f2dec2844 answers_sha256=a48dd6c216630ae46c179e3772cd9d024bc007126ab505d5cac84433500c18ad unknown_commands=0
2026-12-02 09:22:14 UTC  DONE  all conditions hold
2026-12-02 09:30:31 UTC  APPLY  places=9 changed=5 page_sha256=dc037f3612654c0ed103146917451df118e5224ab606b0352363c45f2dec2844 answers_sha256=a48dd6c216630ae46c179e3772cd9d024bc007126ab505d5cac84433500c18ad unknown_commands=0
2026-12-02 09:30:31 UTC  DONE  all conditions hold
2026-12-02 09:32:14 UTC  DONE  all conditions hold
```
