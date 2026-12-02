# How the run worked: Q80_07_80_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q80_07_80_043

Page: cote 80, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 09:47:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 19 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 21 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

19 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 10 |
| low | 3 |
| medium | 6 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:10:59 UTC  PLACES  places=19 pictures=5 his=0 placed_by_map=20
2026-12-02 09:12:36 UTC  CROP  P01 P01_c01.jpg scan_box=760,41,955,137 size=700x345
2026-12-02 09:12:36 UTC  CROP  P03 P03_c01.jpg scan_box=548,220,820,291 size=700x183
2026-12-02 09:12:36 UTC  CROP  P04 P04_c01.jpg scan_box=722,424,974,500 size=700x211
2026-12-02 09:12:37 UTC  CROP  P05 P05_c01.jpg scan_box=617,490,1348,668 size=700x170
2026-12-02 09:12:37 UTC  CROP  P06 P06_c01.jpg scan_box=264,813,850,878 size=700x78
2026-12-02 09:12:38 UTC  CROP  P07 P07_c01.jpg scan_box=565,1032,1083,1167 size=700x182
2026-12-02 09:12:38 UTC  CROP  P08 P08_c01.jpg scan_box=1348,1016,1658,1163 size=700x332
2026-12-02 09:12:38 UTC  CROP  P11 P11_c01.jpg scan_box=1112,1250,1328,1365 size=700x373
2026-12-02 09:12:39 UTC  CROP  P13 P13_c01.jpg scan_box=325,1332,543,1433 size=700x324
2026-12-02 09:12:39 UTC  CROP  P14 P14_c01.jpg scan_box=807,1486,924,1602 size=700x694
2026-12-02 09:12:40 UTC  CROP  P16 P16_c01.jpg scan_box=524,1701,906,1820 size=700x218
2026-12-02 09:12:40 UTC  CROP  P17 P17_c01.jpg scan_box=229,1862,773,1958 size=700x124
2026-12-02 09:12:40 UTC  CROP  P18 P18_c01.jpg scan_box=1013,1852,1119,1944 size=700x608
2026-12-02 09:12:41 UTC  CROP  P20 P20_c01.jpg scan_box=668,2000,837,2098 size=700x406
2026-12-02 09:12:41 UTC  CROP  P20 P20_c02.jpg scan_box=1008,2023,1638,2161 size=700x153
2026-12-02 09:12:42 UTC  CROP  P21 P21_c01.jpg scan_box=23,479,308,893 size=482x700 on=G02
2026-12-02 09:12:42 UTC  CROP  P22 P22_c01.jpg scan_box=8,778,433,1155 size=700x621 on=G03
2026-12-02 09:12:42 UTC  CROP  P23 P23_c01.jpg scan_box=9,961,501,1516 size=621x700 on=G03
2026-12-02 09:12:43 UTC  CROP  P24 P24_c01.jpg scan_box=16,1942,407,2204 size=700x469 on=G05
2026-12-02 09:14:54 UTC  CROP  P05 P05_c02.jpg scan_box=858,576,1081,691 size=700x361 on=G02
2026-12-02 09:14:54 UTC  CROP  P24 P24_c02.jpg scan_box=320,1882,627,2052 size=700x388 on=G05
2026-12-02 09:15:39 UTC  READINGS  places=19 letters=37 seen_sha256=d072afdeb75c76635c49746601071f09d00143eabd3537a96250dbed6a69f79b
2026-12-02 09:20:10 UTC  APPLY  places=19 changed=8 page_sha256=9901af419f10cf732ff6596dfd2e3ca9130d20049b42f1f6c30a7369900bff41 answers_sha256=08eeabd9132143ee9782683a38fdb6b396a736f5a88659df1998c6a450b281ff unknown_commands=0
2026-12-02 09:20:10 UTC  DONE  all conditions hold
2026-12-02 09:47:29 UTC  DONE  all conditions hold
```
