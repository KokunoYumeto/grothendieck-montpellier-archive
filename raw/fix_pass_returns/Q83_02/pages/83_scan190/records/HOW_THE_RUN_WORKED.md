# How the run worked: Q83_02_83_190

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q83_02_83_190

Page: cote 83, scan 190. Written by tools/done.py from out/progress.log, 2026-12-02 13:50:46 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 4 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:11:41 UTC  PLACES  places=9 pictures=5 his=0 placed_by_map=14
2026-12-02 13:13:15 UTC  CROP  P01 P01_c01.jpg scan_box=1017,25,1135,162 size=603x700
2026-12-02 13:13:15 UTC  CROP  P02 P02_c01.jpg scan_box=174,243,291,329 size=700x515
2026-12-02 13:13:15 UTC  CROP  P03 P03_c01.jpg scan_box=642,200,899,319 size=700x324
2026-12-02 13:13:15 UTC  CROP  P04 P04_c01.jpg scan_box=313,360,408,431 size=700x523
2026-12-02 13:13:16 UTC  CROP  P07 P07_c01.jpg scan_box=587,741,809,853 size=700x353
2026-12-02 13:13:16 UTC  CROP  P07 P07_c02.jpg scan_box=816,734,1252,849 size=700x185
2026-12-02 13:13:16 UTC  CROP  P08 P08_c01.jpg scan_box=430,925,929,1043 size=700x166
2026-12-02 13:13:16 UTC  CROP  P08 P08_c02.jpg scan_box=895,1011,1114,1090 size=700x253
2026-12-02 13:13:16 UTC  CROP  P08 P08_c03.jpg scan_box=686,1095,992,1201 size=700x242
2026-12-02 13:13:17 UTC  CROP  P09 P09_c01.jpg scan_box=240,1299,565,1407 size=700x233
2026-12-02 13:13:17 UTC  CROP  P10 P10_c01.jpg scan_box=237,1530,522,1621 size=700x224
2026-12-02 13:13:17 UTC  CROP  P12 P12_c01.jpg scan_box=381,1828,782,1933 size=700x183
2026-12-02 13:15:34 UTC  READINGS  places=9 letters=16 seen_sha256=329c2b77f527e7ca0397d0df5b929a53848b40ff20139313af52889eecfed6e0
2026-12-02 13:22:50 UTC  CROP  P01 P01_c02.jpg scan_box=572,168,687,236 size=700x414
2026-12-02 13:22:50 UTC  CROP  P06 P06_c01.jpg scan_box=749,477,936,538 size=700x228 on=G02
2026-12-02 13:23:53 UTC  CROP  P13 P13_c01.jpg scan_box=1364,2000,1578,2074 size=700x242
2026-12-02 13:24:15 UTC  CROP  X01 X01_c01.jpg scan_box=1392,2013,1509,2074 size=700x365 on=G04
2026-12-02 13:25:30 UTC  APPLY  places=9 changed=7 page_sha256=14ddcefaa7252c754f91cb3342d3841ceac9b404085fd90ed3d30057c13a72d4 answers_sha256=71a4732fdc2b8b99110fec7033cd7334740b38af8380aa3d18ad15b69fa6b133 unknown_commands=0
2026-12-02 13:25:30 UTC  DONE  all conditions hold
2026-12-02 13:49:51 UTC  APPLY  places=9 changed=7 page_sha256=14ddcefaa7252c754f91cb3342d3841ceac9b404085fd90ed3d30057c13a72d4 answers_sha256=d8c7489c3c9cd79b7cd4813e0e02dcad32406d1f99c0fc300e3e53fa2285f73a unknown_commands=0
2026-12-02 13:49:51 UTC  DONE  all conditions hold
2026-12-02 13:50:46 UTC  DONE  all conditions hold
```
