# How the run worked: Q118_02_118_029

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q118_02_118_029

Page: cote 118, scan 29. Written by tools/done.py from out/progress.log, 2026-12-02 09:24:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 11 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 15 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

11 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| mine | 3 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 5 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 9 |
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 5 |

Changed without a close-up: none.

## The log

```
2026-12-02 09:11:55 UTC  PLACES  places=11 pictures=5 his=0 placed_by_map=18
2026-12-02 09:12:57 UTC  CROP  P02 P02_c01.jpg scan_box=1172,276,1492,385 size=700x238
2026-12-02 09:12:57 UTC  CROP  P02 P02_c02.jpg scan_box=225,422,497,550 size=700x329
2026-12-02 09:12:57 UTC  CROP  P03 P03_c01.jpg scan_box=533,452,1033,651 size=700x279
2026-12-02 09:12:57 UTC  CROP  P04 P04_c01.jpg scan_box=655,631,891,761 size=700x386
2026-12-02 09:12:57 UTC  CROP  P05 P05_c01.jpg scan_box=1322,602,1532,763 size=700x537
2026-12-02 09:12:58 UTC  CROP  P06 P06_c01.jpg scan_box=448,751,1091,889 size=700x150
2026-12-02 09:12:58 UTC  CROP  P09 P09_c01.jpg scan_box=467,999,680,1091 size=700x302
2026-12-02 09:12:58 UTC  CROP  P10 P10_c01.jpg scan_box=267,1124,810,1218 size=700x121
2026-12-02 09:12:58 UTC  CROP  P11 P11_c01.jpg scan_box=830,1111,1354,1220 size=700x146
2026-12-02 09:12:58 UTC  CROP  P12 P12_c01.jpg scan_box=250,1340,547,1461 size=700x285 on=G04
2026-12-02 09:12:58 UTC  CROP  P13 P13_c01.jpg scan_box=654,1306,1399,1441 size=700x127
2026-12-02 09:12:59 UTC  CROP  P16 P16_c01.jpg scan_box=795,1590,1207,1697 size=700x182
2026-12-02 09:13:54 UTC  CROP  P19 P19_c01.jpg scan_box=15,2075,372,2203 size=700x251 on=page.jpg
2026-12-02 09:13:54 UTC  CROP  P04 P04_c02.jpg scan_box=747,664,800,718 size=687x700
2026-12-02 09:13:54 UTC  CROP  P06 P06_c02.jpg scan_box=871,751,1209,838 size=700x180
2026-12-02 09:15:02 UTC  READINGS  places=11 letters=21 seen_sha256=0e31cfcccd5d341cf57c00f11f1587ecb2e21510a204b2a2ff7ca8627f8c233c
2026-12-02 09:16:32 UTC  APPLY  places=11 changed=6 page_sha256=3c8e2aa990d3c8782ea3e2eb73319670e5e08a0714ea691b504c4d3fcd7ef978 answers_sha256=3c1b9b6eb19adc27369711ef1b62a056917f35d6540f606220abc60811081a7b unknown_commands=0
2026-12-02 09:16:32 UTC  DONE  all conditions hold
2026-12-02 09:24:56 UTC  DONE  all conditions hold
```
