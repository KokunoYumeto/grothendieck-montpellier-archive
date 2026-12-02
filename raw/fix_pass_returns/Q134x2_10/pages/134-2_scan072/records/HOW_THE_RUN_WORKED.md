# How the run worked: Q134x2_10_134-2_072

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q134x2_10_134-2_072

Page: cote 134-2, scan 72. Written by tools/done.py from out/progress.log, 2026-12-02 13:23:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 11 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |
| STROKE | 8 |

| confidence | places |
|---|---|
| high | 11 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| kept, on a close-up | 11 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:08:29 UTC  PLACES  places=11 pictures=8 his=0 placed_by_map=36
2026-12-02 13:10:05 UTC  CROP  P05 P05_c01.jpg scan_box=294,271,449,326 size=700x248
2026-12-02 13:10:05 UTC  CROP  P06 P06_c01.jpg scan_box=1374,397,1504,445 size=700x258
2026-12-02 13:10:05 UTC  CROP  P10 P10_c01.jpg scan_box=619,515,771,583 size=700x313
2026-12-02 13:10:05 UTC  CROP  P11 P11_c01.jpg scan_box=558,580,947,669 size=700x160
2026-12-02 13:10:06 UTC  CROP  P12 P12_c01.jpg scan_box=1195,578,1350,670 size=700x415
2026-12-02 13:10:06 UTC  CROP  P20 P20_c01.jpg scan_box=1259,1130,1569,1209 size=700x178
2026-12-02 13:10:06 UTC  CROP  P21 P21_c01.jpg scan_box=1089,1192,1220,1261 size=700x369
2026-12-02 13:10:06 UTC  CROP  P23 P23_c01.jpg scan_box=860,1263,1260,1331 size=700x119
2026-12-02 13:10:06 UTC  CROP  P27 P27_c01.jpg scan_box=1409,1326,1454,1383 size=553x700
2026-12-02 13:10:06 UTC  CROP  P29 P29_c01.jpg scan_box=295,1458,468,1535 size=700x312
2026-12-02 13:10:07 UTC  CROP  P31 P31_c01.jpg scan_box=551,1588,802,1663 size=700x209
2026-12-02 13:10:07 UTC  CROP  P31 P31_c02.jpg scan_box=978,1587,1150,1671 size=700x342
2026-12-02 13:11:00 UTC  READINGS  places=11 letters=22 seen_sha256=da2ae6890331796fd000ffaabfdaa9006377135a091afa4dd26e70b71d68394c
2026-12-02 13:12:24 UTC  CROP  P08 P08_c01.jpg scan_box=691,467,956,526 size=700x156
2026-12-02 13:12:24 UTC  CROP  P20 P20_c02.jpg scan_box=300,1130,537,1193 size=700x186
2026-12-02 13:12:24 UTC  CROP  P23 P23_c02.jpg scan_box=1202,1265,1268,1324 size=700x626
2026-12-02 13:13:26 UTC  APPLY  places=11 changed=0 page_sha256=8c2edb899d63bce64f0af3e8556c6bdc69722e5a3cef65a02fea49e49dc26863 answers_sha256=ade1776c19e0eb693a7515056b69cdb9784e1a74e002dec4be60434896caa65e unknown_commands=0
2026-12-02 13:13:26 UTC  DONE  all conditions hold
2026-12-02 13:23:56 UTC  DONE  all conditions hold
```
