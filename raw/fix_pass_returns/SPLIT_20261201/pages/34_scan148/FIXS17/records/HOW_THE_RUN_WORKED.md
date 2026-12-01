# How the run worked: FIXS17_34_148

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS17_34_148

Page: cote 34, scan 148. Written by tools/done.py from out/progress.log, 2026-12-01 15:12:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 6 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

6 places listed.

| by choice | places |
|---|---|
| a letter | 5 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PLAIN | 2 |
| SKELETON | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:11:21 UTC  PLACES  places=6 pictures=3 his=0 placed_by_map=6
2026-12-01 15:11:35 UTC  CROP  P03 P03_c01.jpg scan_box=249,235,363,312 size=700x473
2026-12-01 15:11:35 UTC  CROP  P04 P04_c01.jpg scan_box=434,236,537,310 size=700x503
2026-12-01 15:11:35 UTC  CROP  P06 P06_c01.jpg scan_box=871,329,1101,408 size=700x240
2026-12-01 15:11:35 UTC  CROP  P15 P15_c01.jpg scan_box=1556,1234,1618,1317 size=523x700
2026-12-01 15:11:35 UTC  CROP  P17 P17_c01.jpg scan_box=302,1780,384,1878 size=586x700 on=G03
2026-12-01 15:11:35 UTC  CROP  P19 P19_c01.jpg scan_box=298,1812,578,1898 size=700x215
2026-12-01 15:11:35 UTC  CROP  P19 P19_c02.jpg scan_box=544,1812,970,1895 size=700x136
2026-12-01 15:11:47 UTC  CROP  P17 P17_c02.jpg scan_box=280,1205,515,1282 size=700x229
2026-12-01 15:11:56 UTC  CROP  P17 P17_c03.jpg scan_box=282,1497,572,1583 size=700x208 on=G02
2026-12-01 15:11:56 UTC  CROP  P03 P03_c02.jpg scan_box=314,257,427,315 size=700x359 on=G01
2026-12-01 15:12:06 UTC  READINGS  places=6 letters=11 seen_sha256=bdd7569f65a0738a4719c0a3359665f4c070895904b08e4289720d4d3b0167ae
2026-12-01 15:12:30 UTC  APPLY  places=6 changed=0 page_sha256=b256e955c1bf5bde7bb600c3a43d728142ab86415363368c300413f2c471257e answers_sha256=04d060e6948dd8ed558abceb44c92ebacba1ea976599adc90c148459a952de82 unknown_commands=0
2026-12-01 15:12:32 UTC  DONE  all conditions hold
```
