# How the run worked: Q132_03_132_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q132_03_132_019

Page: cote 132, scan 19. Written by tools/done.py from out/progress.log, 2026-12-02 09:55:45 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 21 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 25 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

21 places listed.

| by choice | places |
|---|---|
| a letter | 9 |
| mine | 2 |
| open | 10 |

| decided by | places |
|---|---|
| INK | 6 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 6 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| kept, on a close-up | 9 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:38:33 UTC  PLACES  places=21 pictures=4 his=0 placed_by_map=22
2026-12-02 09:40:20 UTC  CROP  P01 P01_c01.jpg scan_box=231,19,625,163 size=700x256 on=page.jpg
2026-12-02 09:40:20 UTC  CROP  P01 P01_c02.jpg scan_box=203,125,792,430 size=700x362 on=M01
2026-12-02 09:40:20 UTC  CROP  P02 P02_c01.jpg scan_box=539,14,1082,102 size=700x113
2026-12-02 09:40:21 UTC  CROP  P02 P02_c02.jpg scan_box=1008,15,1636,98 size=700x93
2026-12-02 09:40:21 UTC  CROP  P03 P03_c01.jpg scan_box=440,155,628,227 size=700x268
2026-12-02 09:40:21 UTC  CROP  P04 P04_c01.jpg scan_box=604,158,664,225 size=627x700
2026-12-02 09:40:21 UTC  CROP  P05 P05_c01.jpg scan_box=1002,147,1230,211 size=700x196
2026-12-02 09:40:21 UTC  CROP  P06 P06_c01.jpg scan_box=1408,237,1520,298 size=700x381
2026-12-02 09:40:48 UTC  CROP  P07 P07_c01.jpg scan_box=1593,235,1663,285 size=700x500
2026-12-02 09:40:48 UTC  CROP  P08 P08_c01.jpg scan_box=1266,319,1653,397 size=700x141
2026-12-02 09:40:48 UTC  CROP  P10 P10_c01.jpg scan_box=1147,397,1656,482 size=700x117
2026-12-02 09:40:49 UTC  CROP  P11 P11_c01.jpg scan_box=323,380,602,520 size=700x351 on=M01
2026-12-02 09:40:49 UTC  CROP  P14 P14_c01.jpg scan_box=317,540,658,724 size=700x378 on=M01
2026-12-02 09:40:49 UTC  CROP  P15 P15_c01.jpg scan_box=319,690,697,802 size=700x207 on=M01
2026-12-02 09:40:49 UTC  CROP  P16 P16_c01.jpg scan_box=489,800,710,874 size=700x234 on=M01
2026-12-02 09:40:49 UTC  CROP  P17 P17_c01.jpg scan_box=1078,500,1660,770 size=700x325 on=G02
2026-12-02 09:41:18 UTC  CROP  P18 P18_c01.jpg scan_box=584,971,864,1040 size=700x172
2026-12-02 09:41:18 UTC  CROP  P19 P19_c01.jpg scan_box=699,1032,797,1088 size=700x400
2026-12-02 09:41:18 UTC  CROP  P20 P20_c01.jpg scan_box=795,1026,888,1076 size=700x376
2026-12-02 09:41:18 UTC  CROP  P21 P21_c01.jpg scan_box=910,1019,1204,1097 size=700x186
2026-12-02 09:41:18 UTC  CROP  P22 P22_c01.jpg scan_box=759,1081,1361,1172 size=700x106
2026-12-02 09:41:18 UTC  CROP  P24 P24_c01.jpg scan_box=7,406,304,736 size=630x700
2026-12-02 09:41:19 UTC  CROP  P24 P24_c02.jpg scan_box=7,723,387,1070 size=700x639
2026-12-02 09:41:19 UTC  CROP  P06 P06_c02.jpg scan_box=1202,227,1333,300 size=700x390
2026-12-02 09:41:19 UTC  CROP  P02 P02_c03.jpg scan_box=568,113,1170,236 size=700x143
2026-12-02 09:42:59 UTC  READINGS  places=21 letters=40 seen_sha256=327e24cff00ef29949e9f908199e51ca338a74ad3bf222c04efd190cf8553b8b
2026-12-02 09:53:10 UTC  APPLY  places=21 changed=11 page_sha256=74b19c6ab83b3d7b35b9ea8a9aa64a263d880461637e0f36844601dc8a194884 answers_sha256=9612650656f8d4f52f6f9f39dc3303c8381da3e748ef35aef58561c7f58c1726 unknown_commands=0
2026-12-02 09:53:10 UTC  DONE  all conditions hold
2026-12-02 09:53:47 UTC  DONE  all conditions hold
2026-12-02 09:55:45 UTC  DONE  all conditions hold
```
