# How the run worked: Q150s_01_150_016

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q150s_01_150_016

Page: cote 150, scan 16. Written by tools/done.py from out/progress.log, 2026-12-02 16:33:29 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 16 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 1 |

## Places

16 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 6 |
| open | 8 |

| decided by | places |
|---|---|
| INK | 5 |
| PAGE | 2 |
| SKELETON | 2 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 6 |

Flags (out/flags.tsv): 3.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 11 |
| changed, without a close-up | 1 |
| kept, on a close-up | 5 |

Changed without a close-up: P19 (none (G04 x1.00)).

## The log

```
2026-12-02 16:20:54 UTC  PLACES  places=16 pictures=6 his=0 placed_by_map=27
2026-12-02 16:21:15 UTC  CROP  P01 P01_c01.jpg scan_box=67,19,157,87 size=700x529 on=G01
2026-12-02 16:21:15 UTC  CROP  P02 P02_c01.jpg scan_box=476,94,820,157 size=700x128 on=G01
2026-12-02 16:21:16 UTC  CROP  P03 P03_c01.jpg scan_box=293,167,418,241 size=700x414 on=G01
2026-12-02 16:21:16 UTC  CROP  P04 P04_c01.jpg scan_box=495,163,702,245 size=700x277 on=G01
2026-12-02 16:21:16 UTC  CROP  P06 P06_c01.jpg scan_box=1431,386,1687,495 size=700x298 on=G01
2026-12-02 16:21:16 UTC  CROP  P08 P08_c01.jpg scan_box=1158,628,1447,698 size=700x170 on=G02
2026-12-02 16:21:16 UTC  CROP  P10 P10_c01.jpg scan_box=811,709,1211,788 size=700x138 on=G02
2026-12-02 16:21:16 UTC  CROP  P13 P13_c01.jpg scan_box=839,884,1021,936 size=700x200 on=G02
2026-12-02 16:21:17 UTC  CROP  P15 P15_c01.jpg scan_box=676,930,1304,1016 size=700x96 on=G03
2026-12-02 16:21:17 UTC  CROP  P22 P22_c01.jpg scan_box=943,1818,1077,1892 size=700x387 on=G04
2026-12-02 16:21:17 UTC  CROP  P25 P25_c01.jpg scan_box=1158,2101,1539,2172 size=700x130 on=G05
2026-12-02 16:21:17 UTC  CROP  P30 P30_c01.jpg scan_box=25,1634,307,1880 size=700x611 on=M01
2026-12-02 16:21:17 UTC  CROP  P31 P31_c01.jpg scan_box=27,1867,257,2062 size=700x593 on=M01
2026-12-02 16:21:17 UTC  CROP  P32 P32_c01.jpg scan_box=56,2047,308,2304 size=686x700 on=M01
2026-12-02 16:21:25 UTC  CROP  P06 P06_c02.jpg scan_box=541,469,671,562 size=700x501 on=G01
2026-12-02 16:21:26 UTC  CROP  P15 P15_c02.jpg scan_box=909,920,1153,1005 size=700x244 on=G03
2026-12-02 16:21:26 UTC  CROP  P28 P28_c01.jpg scan_box=20,20,164,132 size=700x544 on=page.jpg
2026-12-02 16:22:00 UTC  READINGS  places=16 letters=18 seen_sha256=0f766e2dbbfe6cff9f5eaae575d346af30386707e853c32202de019708fbd14d
2026-12-02 16:22:09 UTC  CROP  X01 X01_c01.jpg scan_box=1085,1825,1339,1902 size=700x212 on=G04
2026-12-02 16:22:09 UTC  CROP-REFUSED  P13 used=18 cap=18
2026-12-02 16:22:34 UTC  CROP  X02 X02_c01.jpg scan_box=874,2209,1058,2252 size=700x164 on=G05
2026-12-02 16:24:31 UTC  APPLY  places=16 changed=12 page_sha256=4661cd7aaa089639e09df3859ca77b825bad971a34c5f163aee6047512da9b9b answers_sha256=c5d8fef1cd46a3cbc60660d883c3a37cb866b6f3e7ea48d4dacfd62a039f5838 unknown_commands=0
2026-12-02 16:24:31 UTC  DONE  all conditions hold
2026-12-02 16:30:33 UTC  DONE  all conditions hold
2026-12-02 16:33:29 UTC  DONE  all conditions hold
```
