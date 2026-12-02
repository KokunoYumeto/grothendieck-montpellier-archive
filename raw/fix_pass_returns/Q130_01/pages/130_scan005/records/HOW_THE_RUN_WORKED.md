# How the run worked: Q130_01_130_005

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q130_01_130_005

Page: cote 130, scan 5. Written by tools/done.py from out/progress.log, 2026-12-02 12:54:00 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 13 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 16 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

13 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| mine | 3 |
| open | 5 |

| decided by | places |
|---|---|
| INK | 3 |
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 6 |

| confidence | places |
|---|---|
| high | 8 |
| low | 2 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 6 |
| kept, on a close-up | 7 |

Changed without a close-up: none.

## The log

```
2026-12-02 12:30:56 UTC  PLACES  places=13 pictures=6 his=0 placed_by_map=21
2026-12-02 12:32:09 UTC  CROP  P01 P01_c01.jpg scan_box=299,43,378,103 size=700x532
2026-12-02 12:32:09 UTC  CROP  P04 P04_c01.jpg scan_box=1152,47,1400,133 size=700x243
2026-12-02 12:32:10 UTC  CROP  P05 P05_c01.jpg scan_box=282,153,469,225 size=700x270
2026-12-02 12:32:10 UTC  CROP  P08 P08_c01.jpg scan_box=780,519,1073,632 size=700x270
2026-12-02 12:32:10 UTC  CROP  P09 P09_c01.jpg scan_box=378,684,732,860 size=700x348
2026-12-02 12:32:10 UTC  CROP  P09 P09_c02.jpg scan_box=810,672,1293,759 size=700x126
2026-12-02 12:32:10 UTC  CROP  P09 P09_c03.jpg scan_box=1316,663,1653,837 size=700x361
2026-12-02 12:32:11 UTC  CROP  P10 P10_c01.jpg scan_box=408,805,1121,899 size=700x92
2026-12-02 12:32:11 UTC  CROP  P11 P11_c01.jpg scan_box=551,911,910,995 size=700x164
2026-12-02 12:32:11 UTC  CROP  P13 P13_c01.jpg scan_box=1074,1355,1204,1491 size=669x700
2026-12-02 12:32:11 UTC  CROP  P13 P13_c02.jpg scan_box=1217,1332,1544,1436 size=700x223
2026-12-02 12:32:11 UTC  CROP  P18 P18_c01.jpg scan_box=665,1930,849,1995 size=700x247
2026-12-02 12:32:11 UTC  CROP  P21 P21_c01.jpg scan_box=734,2020,1042,2117 size=700x220
2026-12-02 12:32:12 UTC  CROP  P22 P22_c01.jpg scan_box=18,89,256,273 size=700x541 on=G01
2026-12-02 12:32:12 UTC  CROP  P23 P23_c01.jpg scan_box=17,709,321,1144 size=489x700 on=G03
2026-12-02 12:32:12 UTC  CROP  P24 P24_c01.jpg scan_box=3,1582,294,2018 size=467x700 on=page.jpg
2026-12-02 12:33:30 UTC  READINGS  places=13 letters=23 seen_sha256=57cb871272a49eaac16dcacb993cc38355689bcf149d0679dac7842160bc358c
2026-12-02 12:37:00 UTC  APPLY  places=13 changed=6 page_sha256=df1ea9356060f742e1849cfdeade7eaf78b9bcb36de7929eae97da9208935d6c answers_sha256=b93f768fcd5b172f65c669e13efdce460fcabe9a6a318d68362f5cceef98647a unknown_commands=0
2026-12-02 12:37:00 UTC  DONE  all conditions hold
2026-12-02 12:52:39 UTC  APPLY  places=13 changed=6 page_sha256=df1ea9356060f742e1849cfdeade7eaf78b9bcb36de7929eae97da9208935d6c answers_sha256=b850d2c5615589cdbda0ec4d212677555dd7e3d7cb0bca34d089ba9bb3a34a57 unknown_commands=0
2026-12-02 12:52:39 UTC  DONE  all conditions hold
2026-12-02 12:54:00 UTC  DONE  all conditions hold
```
