# How the run worked: N34_14_34_162

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_14_34_162

Page: cote 34, scan 162. Written by tools/done.py from out/progress.log, 2026-12-01 18:08:25 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 7 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

7 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| SENSE | 2 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 3 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 17:53:45 UTC  PLACES  places=7 pictures=2 his=0 placed_by_map=7
2026-12-01 17:54:18 UTC  CROP  P02 P02_c01.jpg scan_box=471,471,885,613 size=700x240
2026-12-01 17:54:19 UTC  CROP  P02 P02_c02.jpg scan_box=475,602,1009,727 size=700x164
2026-12-01 17:54:19 UTC  CROP  P02 P02_c03.jpg scan_box=914,473,1174,602 size=700x347
2026-12-01 17:54:19 UTC  CROP  P02 P02_c04.jpg scan_box=1227,497,1323,571 size=700x540
2026-12-01 17:54:19 UTC  CROP  P05 P05_c01.jpg scan_box=1055,800,1239,870 size=700x266
2026-12-01 17:54:19 UTC  CROP  P06 P06_c01.jpg scan_box=1360,870,1425,932 size=700x668
2026-12-01 17:54:20 UTC  CROP  P07 P07_c01.jpg scan_box=275,1067,422,1144 size=700x367
2026-12-01 17:54:20 UTC  CROP  P08 P08_c01.jpg scan_box=510,1065,627,1138 size=700x437
2026-12-01 17:54:20 UTC  CROP  P11 P11_c01.jpg scan_box=277,1163,359,1238 size=700x640
2026-12-01 17:54:20 UTC  CROP  P12 P12_c01.jpg scan_box=692,1160,890,1244 size=700x297
2026-12-01 17:55:00 UTC  READINGS  places=7 letters=14 seen_sha256=840026e51ef64f26ab163ef3e2ddc1e0f8b773508044bafdc8d56d8e7502a878
2026-12-01 17:56:16 UTC  APPLY  places=7 changed=2 page_sha256=6905a168c270e0539aca43b7af67179cb65c9d981709901596d40f017f43acc7 answers_sha256=a2aef0eda3f8f5fb9b6aee53af8de59c04840c2dac92bef712c8dbc6a3e98cb2 unknown_commands=0
2026-12-01 17:56:16 UTC  DONE  all conditions hold
2026-12-01 18:08:25 UTC  DONE  all conditions hold
```
