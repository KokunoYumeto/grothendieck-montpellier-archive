# How the run worked: Q142s_14_142_115

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q142s_14_142_115

Page: cote 142, scan 115. Written by tools/done.py from out/progress.log, 2026-12-02 16:02:57 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 4 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| SENSE | 2 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 3 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 15:56:25 UTC  PLACES  places=10 pictures=7 his=0 placed_by_map=20
2026-12-02 15:57:23 UTC  CROP  P03 P03_c01.jpg scan_box=630,286,1065,401 size=700x185
2026-12-02 15:57:23 UTC  CROP  P10 P10_c01.jpg scan_box=1243,383,1520,487 size=700x263
2026-12-02 15:57:24 UTC  CROP  P11 P11_c01.jpg scan_box=1258,461,1673,560 size=700x167
2026-12-02 15:57:24 UTC  CROP  P11 P11_c02.jpg scan_box=253,602,1388,694 size=700x57
2026-12-02 15:57:25 UTC  CROP  P13 P13_c01.jpg scan_box=505,853,960,972 size=700x183
2026-12-02 15:57:25 UTC  CROP  P17 P17_c01.jpg scan_box=344,1137,865,1291 size=700x207
2026-12-02 15:57:26 UTC  CROP  P22 P22_c01.jpg scan_box=878,1172,1012,1243 size=700x371
2026-12-02 15:57:26 UTC  CROP  P23 P23_c01.jpg scan_box=1014,1171,1125,1244 size=700x460
2026-12-02 15:57:27 UTC  CROP  P24 P24_c01.jpg scan_box=261,1497,397,1585 size=700x453
2026-12-02 15:57:27 UTC  CROP  P28 P28_c01.jpg scan_box=748,1989,908,2071 size=700x359
2026-12-02 15:57:27 UTC  CROP  P32 P32_c01.jpg scan_box=14,1154,415,1771 size=455x700 on=G04
2026-12-02 15:58:31 UTC  CROP  P03 P03_c02.jpg scan_box=773,333,886,392 size=700x365
2026-12-02 15:58:32 UTC  CROP  X01 X01_c01.jpg scan_box=4,1534,268,2010 size=388x700 on=G05
2026-12-02 15:59:34 UTC  READINGS  places=10 letters=12 seen_sha256=969f33513deca400ad0c2f2c6f4b06336547686b8706de96eab8296418dabc73
2026-12-02 16:01:48 UTC  CROP  X02 X02_c01.jpg scan_box=510,238,1018,423 size=700x255 on=G01
2026-12-02 16:01:49 UTC  CROP  P26 P26_c01.jpg scan_box=711,1663,869,1751 size=700x390 on=G05
2026-12-02 16:02:57 UTC  APPLY  places=10 changed=10 page_sha256=c1bebdda005f3d6781cb705f0054e8c82210f59332ee37e78ede0a1eceb05147 answers_sha256=4b2f20c67d35cc561be2e8c5b6b924f0f7cbcbc59d2882e4faea00808da9475f unknown_commands=0
2026-12-02 16:02:57 UTC  DONE  all conditions hold
```
