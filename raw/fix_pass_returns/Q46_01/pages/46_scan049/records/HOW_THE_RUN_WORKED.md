# How the run worked: Q46_01_46_049

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_01_46_049

Page: cote 46, scan 49. Written by tools/done.py from out/progress.log, 2026-12-03 11:50:20 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 4 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 2 |
| SENSE | 2 |
| SKELETON | 2 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 6 |
| low | 2 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 11:45:44 UTC  PLACES  places=10 pictures=2 his=0 placed_by_map=10
2026-12-03 11:46:26 UTC  CROP  P01 P01_c01.jpg scan_box=443,92,610,182 size=700x377
2026-12-03 11:46:26 UTC  CROP  P02 P02_c01.jpg scan_box=1148,226,1318,330 size=700x428
2026-12-03 11:46:26 UTC  CROP  P02 P02_c02.jpg scan_box=173,240,354,396 size=700x603
2026-12-03 11:46:27 UTC  CROP  P03 P03_c01.jpg scan_box=936,398,1123,480 size=700x307
2026-12-03 11:46:27 UTC  CROP  P04 P04_c01.jpg scan_box=671,489,759,572 size=700x660
2026-12-03 11:46:27 UTC  CROP  P05 P05_c01.jpg scan_box=869,778,1542,856 size=700x81 on=G02
2026-12-03 11:46:27 UTC  CROP  P06 P06_c01.jpg scan_box=342,586,597,696 size=700x302 on=G02
2026-12-03 11:46:27 UTC  CROP  P07 P07_c01.jpg scan_box=914,580,1230,685 size=700x233 on=G02
2026-12-03 11:46:28 UTC  CROP  P08 P08_c01.jpg scan_box=1346,556,1649,667 size=700x256
2026-12-03 11:46:28 UTC  CROP  P09 P09_c01.jpg scan_box=810,669,1193,751 size=700x150
2026-12-03 11:46:28 UTC  CROP  P10 P10_c01.jpg scan_box=357,775,928,912 size=700x168
2026-12-03 11:47:04 UTC  CROP  P05 P05_c02.jpg scan_box=806,491,1600,584 size=700x82
2026-12-03 11:47:29 UTC  READINGS  places=10 letters=19 seen_sha256=181e4aded76419c94a223374c63411b2e17bb60b7a77e1aa4f80fb3d9ada69b2
2026-12-03 11:48:31 UTC  CROP  P07 P07_c02.jpg scan_box=1020,596,1099,688 size=601x700 on=G02
2026-12-03 11:48:31 UTC  CROP  P10 P10_c02.jpg scan_box=712,787,922,881 size=700x313
2026-12-03 11:50:19 UTC  APPLY  places=10 changed=10 page_sha256=9806024225358a33dd49ce23ce4f266ce5a2312fee41381b380b537fe719f539 answers_sha256=2d832812c9812aaa390618284babb8857fa5b3f8da579eb41c8e2daeb16f938f unknown_commands=0
2026-12-03 11:50:20 UTC  DONE  all conditions hold
```
