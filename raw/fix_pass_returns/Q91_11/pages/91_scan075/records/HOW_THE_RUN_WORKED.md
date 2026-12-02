# How the run worked: Q91_11_91_075

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q91_11_91_075

Page: cote 91, scan 75. Written by tools/done.py from out/progress.log, 2026-12-02 13:00:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 5 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:35:56 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=27
2026-12-02 12:36:52 UTC  CROP  P04 P04_c01.jpg scan_box=422,278,527,370 size=700x613
2026-12-02 12:36:52 UTC  CROP  P10 P10_c01.jpg scan_box=366,906,674,996 size=700x205
2026-12-02 12:36:52 UTC  CROP  P12 P12_c01.jpg scan_box=375,998,496,1089 size=700x526
2026-12-02 12:36:52 UTC  CROP  P13 P13_c01.jpg scan_box=1306,996,1526,1086 size=700x286
2026-12-02 12:36:52 UTC  CROP  P15 P15_c01.jpg scan_box=1150,1352,1606,1459 size=700x164
2026-12-02 12:36:53 UTC  CROP  P21 P21_c01.jpg scan_box=1489,1973,1747,2046 size=700x198
2026-12-02 12:36:53 UTC  CROP  P24 P24_c01.jpg scan_box=1066,2058,1341,2130 size=700x183
2026-12-02 12:36:53 UTC  CROP  P28 P28_c01.jpg scan_box=75,675,344,976 size=626x700 on=G01
2026-12-02 12:36:53 UTC  CROP  P29 P29_c01.jpg scan_box=59,663,350,965 size=675x700 on=page.jpg
2026-12-02 12:38:10 UTC  CROP  X01 X01_c01.jpg scan_box=764,1693,905,1769 size=700x377 on=G04
2026-12-02 12:38:51 UTC  READINGS  places=9 letters=17 seen_sha256=9b40cf7458176be6d06986a52588953847fc8148b68705e42877575a9ca6542c
2026-12-02 12:40:20 UTC  CROP  P15 P15_c02.jpg scan_box=404,1470,633,1576 size=700x324
2026-12-02 12:41:37 UTC  APPLY  places=9 changed=5 page_sha256=673ddb91bf433d823ed7be6c0825889252dd31b19ce4ab2315feda163407108d answers_sha256=feaa5a9db86883600bf942f9216ab0ce8d2a18a5de47b1263c5d2d6124633454 unknown_commands=0
2026-12-02 12:41:37 UTC  DONE  all conditions hold
2026-12-02 12:57:56 UTC  DONE  all conditions hold
2026-12-02 12:59:39 UTC  APPLY  places=9 changed=5 page_sha256=673ddb91bf433d823ed7be6c0825889252dd31b19ce4ab2315feda163407108d answers_sha256=5bab6822a0803b5279a42699ad6d585e29254af084cf97a0abfe338516827163 unknown_commands=0
2026-12-02 12:59:39 UTC  DONE  all conditions hold
2026-12-02 13:00:31 UTC  DONE  all conditions hold
```
