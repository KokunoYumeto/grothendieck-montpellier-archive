# How the run worked: Q131_04_131_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q131_04_131_029

Page: cote 131, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:37:05 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 18 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 19 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

18 places listed.

| by choice | places |
|---|---|
| a letter | 11 |
| mine | 1 |
| open | 6 |

| decided by | places |
|---|---|
| INK | 4 |
| PAGE | 2 |
| SKELETON | 5 |
| STROKE | 7 |

| confidence | places |
|---|---|
| high | 11 |
| low | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 10 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 08:57:23 UTC  PLACES  places=18 pictures=4 his=0 placed_by_map=19
2026-12-02 08:58:01 UTC  CROP  P02 P02_c01.jpg scan_box=935,193,1053,272 size=700x469
2026-12-02 08:58:01 UTC  CROP  P03 P03_c01.jpg scan_box=640,276,731,350 size=700x569
2026-12-02 08:58:01 UTC  CROP  P04 P04_c01.jpg scan_box=289,362,792,454 size=700x128
2026-12-02 08:58:01 UTC  CROP  P04 P04_c02.jpg scan_box=1018,365,1294,484 size=700x302
2026-12-02 08:58:02 UTC  CROP  P05 P05_c01.jpg scan_box=1040,773,1255,873 size=700x326
2026-12-02 08:58:02 UTC  CROP  P07 P07_c01.jpg scan_box=1483,967,1669,1067 size=700x376
2026-12-02 08:58:02 UTC  CROP  P09 P09_c01.jpg scan_box=412,1430,715,1540 size=700x254
2026-12-02 08:58:02 UTC  CROP  P10 P10_c01.jpg scan_box=596,1629,682,1708 size=700x643
2026-12-02 08:58:02 UTC  CROP  P13 P13_c01.jpg scan_box=714,1914,802,2008 size=655x700
2026-12-02 08:58:02 UTC  CROP  P14 P14_c01.jpg scan_box=1312,1914,1619,2001 size=700x198
2026-12-02 08:58:03 UTC  CROP  P16 P16_c01.jpg scan_box=1202,2004,1275,2081 size=664x700
2026-12-02 08:58:03 UTC  CROP  P17 P17_c01.jpg scan_box=1280,2004,1369,2085 size=700x637
2026-12-02 08:58:03 UTC  CROP  P18 P18_c01.jpg scan_box=1384,1998,1479,2078 size=700x589
2026-12-02 08:58:03 UTC  CROP  P19 P19_c01.jpg scan_box=1497,1999,1590,2089 size=700x677
2026-12-02 08:59:03 UTC  CROP  P06 P06_c01.jpg scan_box=627,987,911,1077 size=700x222
2026-12-02 08:59:03 UTC  CROP  P11 P11_c01.jpg scan_box=418,1778,497,1866 size=628x700
2026-12-02 08:59:04 UTC  CROP  P12 P12_c01.jpg scan_box=1325,1848,1685,1944 size=700x187 on=page.jpg
2026-12-02 08:59:04 UTC  CROP  P15 P15_c01.jpg scan_box=407,2002,505,2090 size=700x629
2026-12-02 08:59:04 UTC  CROP  P04 P04_c03.jpg scan_box=289,380,402,455 size=700x465
2026-12-02 09:00:06 UTC  READINGS  places=18 letters=36 seen_sha256=5a87f0ebcfb8e327eca930e5a4cc97630855fb8e9f5fcb8b7b7cc853861e784c
2026-12-02 09:03:10 UTC  APPLY  places=18 changed=7 page_sha256=d70ff9e6097593ca1811078001f7f61447498a2df50f816a23db89a482a64645 answers_sha256=4807b43536c2ade2e4040826046ae6d5898a909577f5819bc7595d441e2c1e6f unknown_commands=0
2026-12-02 09:03:10 UTC  DONE  all conditions hold
2026-12-02 09:37:05 UTC  DONE  all conditions hold
```
