# How the run worked: Q133_04_133_031

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q133_04_133_031

Page: cote 133, scan 31. Written by tools/done.py from out/progress.log, 2026-12-02 13:28:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 2 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:20:03 UTC  PLACES  places=13 pictures=5 his=0 placed_by_map=13
2026-12-02 13:21:50 UTC  CROP  P01 P01_c01.jpg scan_box=120,196,482,300 size=700x201
2026-12-02 13:21:50 UTC  CROP  P02 P02_c01.jpg scan_box=109,284,282,364 size=700x324
2026-12-02 13:21:50 UTC  CROP  P03 P03_c01.jpg scan_box=459,417,715,524 size=700x293
2026-12-02 13:21:50 UTC  CROP  P05 P05_c01.jpg scan_box=204,701,430,775 size=700x229
2026-12-02 13:21:51 UTC  CROP  P06 P06_c01.jpg scan_box=555,693,954,792 size=700x174
2026-12-02 13:21:51 UTC  CROP  P08 P08_c01.jpg scan_box=54,824,392,893 size=700x143
2026-12-02 13:21:51 UTC  CROP  P08 P08_c02.jpg scan_box=102,872,424,1033 size=700x350
2026-12-02 13:21:51 UTC  CROP  P09 P09_c01.jpg scan_box=92,1014,696,1130 size=700x134
2026-12-02 13:21:51 UTC  CROP  P10 P10_c01.jpg scan_box=90,1124,459,1236 size=700x212
2026-12-02 13:21:51 UTC  CROP  P10 P10_c02.jpg scan_box=632,1117,1061,1219 size=700x166
2026-12-02 13:21:52 UTC  CROP  P11 P11_c01.jpg scan_box=246,1240,426,1327 size=700x338
2026-12-02 13:21:52 UTC  CROP  P12 P12_c01.jpg scan_box=25,1325,185,1571 size=455x700 on=page.jpg
2026-12-02 13:21:52 UTC  CROP  P13 P13_c01.jpg scan_box=478,1541,569,1596 size=700x423
2026-12-02 13:21:52 UTC  CROP  P14 P14_c01.jpg scan_box=806,1534,1167,1593 size=700x114
2026-12-02 13:21:52 UTC  CROP  P16 P16_c01.jpg scan_box=790,1225,1184,1354 size=700x229 on=page.jpg
2026-12-02 13:23:40 UTC  READINGS  places=13 letters=24 seen_sha256=91669f20a9ad9ac0810482869c88c043c1eae2f43706fe8106a9de2169ed93e4
2026-12-02 13:25:29 UTC  CROP  P08 P08_c03.jpg scan_box=747,864,1070,951 size=700x189 on=G03
2026-12-02 13:25:30 UTC  CROP  P16 P16_c02.jpg scan_box=61,818,401,896 size=700x161 on=G03
2026-12-02 13:27:03 UTC  APPLY  places=13 changed=8 page_sha256=bac1fca71442ec8f0fca281fab108a566f201aa623eb713558ca7f8b96d9d7f6 answers_sha256=fe214ebd8602ea11252733786b5f25e3fd70a781ad9516581472348886529f1f unknown_commands=0
2026-12-02 13:27:03 UTC  DONE  all conditions hold
2026-12-02 13:28:57 UTC  DONE  all conditions hold
```
