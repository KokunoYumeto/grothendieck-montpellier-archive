# How the run worked: Q33_09_33_176

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q33_09_33_176

Page: cote 33, scan 176. Written by tools/done.py from out/progress.log, 2026-12-02 14:17:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 5 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 3 |
| PAGE | 3 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 6 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:16:14 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=14
2026-12-02 13:18:02 UTC  CROP  P02 P02_c01.jpg scan_box=261,283,564,366 size=700x192
2026-12-02 13:18:02 UTC  CROP  P02 P02_c02.jpg scan_box=716,286,1089,374 size=700x165
2026-12-02 13:18:02 UTC  CROP  P03 P03_c01.jpg scan_box=572,408,900,501 size=700x198
2026-12-02 13:18:02 UTC  CROP  P03 P03_c02.jpg scan_box=912,411,1145,503 size=700x276
2026-12-02 13:18:02 UTC  CROP  P03 P03_c03.jpg scan_box=1175,404,1558,503 size=700x181
2026-12-02 13:18:02 UTC  CROP  P06 P06_c01.jpg scan_box=365,759,564,943 size=700x647 on=G02
2026-12-02 13:18:03 UTC  CROP  P07 P07_c01.jpg scan_box=761,751,1096,930 size=700x374
2026-12-02 13:18:03 UTC  CROP  P07 P07_c02.jpg scan_box=1449,768,1728,946 size=700x447
2026-12-02 13:18:03 UTC  CROP  P08 P08_c01.jpg scan_box=365,980,574,1078 size=700x328
2026-12-02 13:18:03 UTC  CROP  P08 P08_c02.jpg scan_box=723,973,1113,1073 size=700x179
2026-12-02 13:18:03 UTC  CROP  P08 P08_c03.jpg scan_box=1136,972,1388,1072 size=700x278
2026-12-02 13:18:03 UTC  CROP  P09 P09_c01.jpg scan_box=952,1115,1212,1214 size=700x267
2026-12-02 13:18:04 UTC  CROP  P10 P10_c01.jpg scan_box=1199,1088,1476,1294 size=700x521
2026-12-02 13:18:04 UTC  CROP  P11 P11_c01.jpg scan_box=651,1232,986,1422 size=700x397
2026-12-02 13:18:04 UTC  CROP  P11 P11_c02.jpg scan_box=1020,1316,1494,1414 size=700x145
2026-12-02 13:18:04 UTC  CROP  P12 P12_c01.jpg scan_box=648,1439,1173,1546 size=700x143
2026-12-02 13:18:04 UTC  CROP  P12 P12_c02.jpg scan_box=1171,1434,1703,1551 size=700x154
2026-12-02 13:18:04 UTC  CROP  P14 P14_c01.jpg scan_box=980,1841,1406,1939 size=700x161
2026-12-02 13:18:05 UTC  CROP  P15 P15_c01.jpg scan_box=387,1977,537,2073 size=700x448
2026-12-02 13:19:48 UTC  READINGS  places=11 letters=20 seen_sha256=df651ebd070764b7c34f3e237686a8331ed7f5ce35bf3cb0b48198a8f0b4e0fc
2026-12-02 13:24:15 UTC  CROP  X01 X01_c01.jpg scan_box=263,140,375,221 size=700x506 on=G01
2026-12-02 13:24:15 UTC  CROP  X02 X02_c01.jpg scan_box=726,539,1077,656 size=700x233 on=G01
2026-12-02 13:24:15 UTC  CROP  X03 X03_c01.jpg scan_box=727,687,854,755 size=700x375 on=G02
2026-12-02 13:25:43 UTC  APPLY  places=11 changed=11 page_sha256=114044a9c1a6094f095d8de65ee961200d2bafa78c8e2d61c30ffb50e8979621 answers_sha256=bcd7a38efeb5832b10933d0419b6c80a8276533416003330cb1c683731df3d0b unknown_commands=0
2026-12-02 13:25:43 UTC  DONE  all conditions hold
2026-12-02 13:51:33 UTC  APPLY  places=11 changed=11 page_sha256=114044a9c1a6094f095d8de65ee961200d2bafa78c8e2d61c30ffb50e8979621 answers_sha256=bcd7a38efeb5832b10933d0419b6c80a8276533416003330cb1c683731df3d0b unknown_commands=0
2026-12-02 13:51:33 UTC  DONE  all conditions hold
2026-12-02 14:17:51 UTC  DONE  all conditions hold
```
