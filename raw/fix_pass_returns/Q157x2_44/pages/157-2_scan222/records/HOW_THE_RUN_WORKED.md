# How the run worked: Q157x2_44_157-2_222

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x2_44_157-2_222

Page: cote 157-2, scan 222. Written by tools/done.py from out/progress.log, 2026-12-03 15:58:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 1 |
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
| SENSE | 1 |
| SKELETON | 3 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 3 |
| low | 2 |
| medium | 5 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| changed, without a close-up | 1 |
| kept, on a close-up | 1 |

Changed without a close-up: X02 (none (G01 x0.78)).

## The log

```
2026-12-03 15:50:35 UTC  PLACES  places=10 pictures=3 his=0 placed_by_map=24
2026-12-03 15:52:00 UTC  CROP  P01 P01_c01.jpg scan_box=792,102,950,174 size=700x319
2026-12-03 15:52:01 UTC  CROP  P02 P02_c01.jpg scan_box=1065,87,1418,182 size=700x188
2026-12-03 15:52:01 UTC  CROP  P04 P04_c01.jpg scan_box=440,178,601,289 size=700x483
2026-12-03 15:52:01 UTC  CROP  P04 P04_c02.jpg scan_box=603,170,951,267 size=700x195
2026-12-03 15:52:01 UTC  CROP  P08 P08_c01.jpg scan_box=796,446,1312,609 size=700x221
2026-12-03 15:52:02 UTC  CROP  P13 P13_c01.jpg scan_box=788,832,1415,1018 size=700x208
2026-12-03 15:52:02 UTC  CROP  P14 P14_c01.jpg scan_box=571,1033,918,1189 size=700x315
2026-12-03 15:52:02 UTC  CROP  P14 P14_c02.jpg scan_box=909,971,1308,1122 size=700x265
2026-12-03 15:52:02 UTC  CROP  P15 P15_c01.jpg scan_box=878,1123,986,1221 size=700x635
2026-12-03 15:52:02 UTC  CROP  P22 P22_c01.jpg scan_box=465,1902,741,1995 size=700x236
2026-12-03 15:52:03 UTC  CROP  P23 P23_c01.jpg scan_box=1043,1928,1359,2019 size=700x202
2026-12-03 15:52:03 UTC  CROP  P24 P24_c01.jpg scan_box=730,2002,1417,2120 size=700x120
2026-12-03 15:53:42 UTC  READINGS  places=10 letters=10 seen_sha256=f406561c3fa0fe37703194d5053962576fc058db708dbc2bc5b342e5806d7e64
2026-12-03 15:56:04 UTC  CROP  X01 X01_c01.jpg scan_box=285,1594,394,1658 size=700x411 on=G03
2026-12-03 15:58:33 UTC  APPLY  places=10 changed=11 page_sha256=c82c0d05dc5b4a5e1c0252c4b7579350d39105a3ebea8e55714616207d8bf206 answers_sha256=5c4e8f18dfa98a1202ed27ef14a371b80f7e20705e2967deb1ecfbe2fdaa5d6d unknown_commands=0
2026-12-03 15:58:33 UTC  DONE  all conditions hold
2026-12-03 15:58:56 UTC  DONE  all conditions hold
```
