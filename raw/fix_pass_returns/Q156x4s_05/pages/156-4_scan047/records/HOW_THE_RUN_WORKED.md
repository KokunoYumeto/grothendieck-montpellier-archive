# How the run worked: Q156x4s_05_156-4_047

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q156x4s_05_156-4_047

Page: cote 156-4, scan 47. Written by tools/done.py from out/progress.log, 2026-12-02 16:35:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 3 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 2 |
| low | 2 |
| medium | 9 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:00:16 UTC  PLACES  places=13 pictures=3 his=0 placed_by_map=20
2026-12-02 16:02:32 UTC  CROP  P02 P02_c01.jpg scan_box=557,158,1178,264 size=700x119
2026-12-02 16:02:32 UTC  CROP  P03 P03_c01.jpg scan_box=1329,231,1524,334 size=700x370
2026-12-02 16:02:32 UTC  CROP  P10 P10_c01.jpg scan_box=309,1081,468,1203 size=700x537
2026-12-02 16:02:32 UTC  CROP  P11 P11_c01.jpg scan_box=957,1144,1170,1251 size=700x352
2026-12-02 16:02:33 UTC  CROP  P12 P12_c01.jpg scan_box=639,1291,861,1375 size=700x265
2026-12-02 16:02:33 UTC  CROP  P16 P16_c01.jpg scan_box=304,1552,490,1693 size=700x531 on=G03
2026-12-02 16:02:33 UTC  CROP  P17 P17_c01.jpg scan_box=1396,1583,1662,1660 size=700x203
2026-12-02 16:02:33 UTC  CROP  P19 P19_c01.jpg scan_box=1452,1968,1677,2080 size=700x348
2026-12-02 16:02:33 UTC  CROP  P20 P20_c01.jpg scan_box=1075,2115,1633,2263 size=700x186
2026-12-02 16:02:33 UTC  CROP  P21 P21_c01.jpg scan_box=4,9,511,1141 size=314x700 on=G01
2026-12-02 16:02:34 UTC  CROP  P23 P23_c01.jpg scan_box=38,1185,267,1393 size=700x636 on=G02
2026-12-02 16:02:34 UTC  CROP  P27 P27_c01.jpg scan_box=30,2144,358,2359 size=700x459 on=G03
2026-12-02 16:02:34 UTC  CROP  P28 P28_c01.jpg scan_box=72,1373,318,1704 size=520x700 on=G02
2026-12-02 16:04:25 UTC  CROP  P21 P21_c02.jpg scan_box=19,0,471,401 size=700x621 on=G01
2026-12-02 16:23:24 UTC  READINGS  places=13 letters=15 seen_sha256=5e748380ef61b0aab7a63ba3e356ac2aef1cefff178b59ab9ad95e80423ad37c
2026-12-02 16:24:57 UTC  CROP  X01 X01_c01.jpg scan_box=1236,680,1657,799 size=700x198 on=G01
2026-12-02 16:26:23 UTC  APPLY  places=13 changed=10 page_sha256=98f49fa99c6d37be397d6e5965c0fb5c986e7fe69b873b580974fde52bad4f73 answers_sha256=8f3bf4a7f1a146ba119a293b7c02867bfa6920769538b75f39bf822dc48082bb unknown_commands=0
2026-12-02 16:26:23 UTC  DONE  all conditions hold
2026-12-02 16:35:35 UTC  DONE  all conditions hold
```
