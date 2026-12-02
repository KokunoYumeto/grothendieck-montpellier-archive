# How the run worked: Q40_06_40_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q40_06_40_027

Page: cote 40, scan 27. Written by tools/done.py from out/progress.log, 2026-12-02 13:09:11 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 3 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 8 |
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 6 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 7 |
| kept, without a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:51:12 UTC  PLACES  places=18 pictures=5 his=0 placed_by_map=20
2026-12-02 12:52:54 UTC  CROP  P01 P01_c01.jpg scan_box=288,89,553,166 size=700x203
2026-12-02 12:52:54 UTC  CROP  P02 P02_c01.jpg scan_box=560,103,661,168 size=700x450
2026-12-02 12:52:55 UTC  CROP  P04 P04_c01.jpg scan_box=1245,196,1512,262 size=700x173
2026-12-02 12:52:55 UTC  CROP  P06 P06_c01.jpg scan_box=1486,678,1734,746 size=700x192
2026-12-02 12:52:55 UTC  CROP  P08 P08_c01.jpg scan_box=1247,860,1537,931 size=700x171
2026-12-02 12:52:55 UTC  CROP  P10 P10_c01.jpg scan_box=699,1175,837,1240 size=700x330
2026-12-02 12:52:56 UTC  CROP  P11 P11_c01.jpg scan_box=1011,1153,1209,1228 size=700x265
2026-12-02 12:52:56 UTC  CROP  P12 P12_c01.jpg scan_box=1070,1245,1217,1325 size=700x381
2026-12-02 12:52:56 UTC  CROP  P13 P13_c01.jpg scan_box=1181,1493,1466,1576 size=700x204
2026-12-02 12:52:56 UTC  CROP  P14 P14_c01.jpg scan_box=891,1603,1019,1685 size=700x448
2026-12-02 12:52:57 UTC  CROP  P16 P16_c01.jpg scan_box=693,1693,880,1779 size=700x322
2026-12-02 12:52:57 UTC  CROP  P16 P16_c02.jpg scan_box=1110,1688,1263,1771 size=700x380
2026-12-02 12:52:57 UTC  CROP  P17 P17_c01.jpg scan_box=495,1914,616,1989 size=700x434
2026-12-02 12:52:58 UTC  CROP  P17 P17_c02.jpg scan_box=998,1871,1130,1969 size=700x520
2026-12-02 12:52:58 UTC  CROP  P20 P20_c01.jpg scan_box=1203,2136,1376,2217 size=700x328
2026-12-02 12:52:58 UTC  CROP  P21 P21_c01.jpg scan_box=11,739,99,839 size=616x700 on=page.jpg
2026-12-02 12:52:58 UTC  CROP  P21 P21_c02.jpg scan_box=15,2150,91,2234 size=633x700 on=page.jpg
2026-12-02 12:55:52 UTC  READINGS  places=18 letters=34 seen_sha256=d15230f297379f2f36dd68e579f306c4e832f35b04dec58c139c657a3dc94c10
2026-12-02 12:57:39 UTC  CROP  P05 P05_c01.jpg scan_box=468,623,677,717 size=700x315
2026-12-02 12:57:40 UTC  CROP  P12 P12_c02.jpg scan_box=1165,1248,1271,1322 size=700x489
2026-12-02 12:59:35 UTC  CROP  X01 X01_c01.jpg scan_box=949,1049,1093,1120 size=700x345 on=G03
2026-12-02 13:02:18 UTC  APPLY  places=18 changed=8 page_sha256=55e782751a601cfb96598b4c3f7f1f21de1bd37e429ed3965941cc14d61aef92 answers_sha256=1b92ecb0bf201905047bb604ef16f909e6a596ab7e7ea3ab921290104c146ee5 unknown_commands=0
2026-12-02 13:02:19 UTC  DONE  all conditions hold
2026-12-02 13:09:11 UTC  DONE  all conditions hold
```
