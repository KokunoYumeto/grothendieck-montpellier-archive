# How the run worked: Q19_08_19_043

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q19_08_19_043

Page: cote 19, scan 43. Written by tools/done.py from out/progress.log, 2026-12-02 12:51:35 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 15 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 17 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

15 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 7 |

| decided by | places |
|---|---|
| INK | 8 |
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:19:38 UTC  PLACES  places=15 pictures=6 his=0 placed_by_map=15
2026-12-02 12:22:35 UTC  CROP  P01 P01_c01.jpg scan_box=1176,1958,1228,2010 size=700x700 on=G06
2026-12-02 12:22:35 UTC  CROP  P02 P02_c01.jpg scan_box=45,1955,230,2025 size=700x265 on=G06
2026-12-02 12:22:35 UTC  CROP  P03 P03_c01.jpg scan_box=1144,1813,1220,1868 size=700x507 on=G06
2026-12-02 12:22:35 UTC  CROP  P04 P04_c01.jpg scan_box=1034,1635,1185,1718 size=700x385 on=G06
2026-12-02 12:22:36 UTC  CROP  P04 P04_c02.jpg scan_box=358,1635,674,1730 size=700x210 on=G06
2026-12-02 12:22:36 UTC  CROP  P05 P05_c01.jpg scan_box=1271,1578,1397,1640 size=700x344 on=G06
2026-12-02 12:22:36 UTC  CROP  P06 P06_c01.jpg scan_box=215,1502,403,1577 size=700x279 on=G05
2026-12-02 12:22:37 UTC  CROP  P08 P08_c01.jpg scan_box=1108,1353,1457,1437 size=700x168 on=G04
2026-12-02 12:22:37 UTC  CROP  P09 P09_c01.jpg scan_box=1039,1154,1221,1206 size=700x200 on=G04
2026-12-02 12:22:37 UTC  CROP  P10 P10_c01.jpg scan_box=806,1086,896,1143 size=700x443 on=G04
2026-12-02 12:22:37 UTC  CROP  P11 P11_c01.jpg scan_box=239,845,442,909 size=700x221 on=G03
2026-12-02 12:22:38 UTC  CROP  P12 P12_c01.jpg scan_box=808,603,1060,767 size=700x456 on=page.jpg
2026-12-02 12:22:38 UTC  CROP  P13 P13_c01.jpg scan_box=985,572,1357,621 size=700x92 on=G02
2026-12-02 12:22:38 UTC  CROP  P13 P13_c02.jpg scan_box=154,422,578,509 size=700x144 on=G02
2026-12-02 12:22:38 UTC  CROP  P14 P14_c01.jpg scan_box=365,204,634,270 size=700x172 on=G01
2026-12-02 12:22:39 UTC  CROP  P14 P14_c02.jpg scan_box=884,125,1458,196 size=700x87 on=G01
2026-12-02 12:22:39 UTC  CROP  P15 P15_c01.jpg scan_box=53,14,465,110 size=700x163 on=G01
2026-12-02 12:24:25 UTC  READINGS  places=15 letters=30 seen_sha256=f77935dec998d244e089e51c6dbb2ae755dfe8b1a793b598ccab8efa31c23f01
2026-12-02 12:25:09 UTC  CROP  P04 P04_c03.jpg scan_box=1377,1653,1424,1796 size=230x700 on=G06
2026-12-02 12:25:09 UTC  CROP  P13 P13_c03.jpg scan_box=692,361,892,408 size=700x164 on=G02
2026-12-02 12:27:02 UTC  APPLY  places=15 changed=4 page_sha256=397cfd1a2fb75a8c6a55127d9caeb781eeeee7ae8e119f699d68c517a6597997 answers_sha256=d0b1f7dc9fc2115fb929d16b0bffa7a733a7b200213f3736d55f7c415ba2c3dd unknown_commands=0
2026-12-02 12:27:02 UTC  DONE  all conditions hold
2026-12-02 12:51:35 UTC  DONE  all conditions hold
```
