# How the run worked: Q149s_07_149_113

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q149s_07_149_113

Page: cote 149, scan 113. Written by tools/done.py from out/progress.log, 2026-12-02 16:28:12 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 11 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| a letter | 2 |
| mine | 7 |
| open | 1 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 3 |
| PLAIN | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 1 |
| kept, without a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 16:03:47 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=13
2026-12-02 16:05:13 UTC  CROP  P01 P01_c01.jpg scan_box=977,45,1380,197 size=700x264
2026-12-02 16:05:13 UTC  CROP  P02 P02_c01.jpg scan_box=1149,197,1255,311 size=651x700
2026-12-02 16:05:13 UTC  CROP  P03 P03_c01.jpg scan_box=286,349,363,430 size=665x700
2026-12-02 16:05:14 UTC  CROP  P04 P04_c01.jpg scan_box=670,327,770,431 size=673x700
2026-12-02 16:05:14 UTC  CROP  P05 P05_c01.jpg scan_box=636,537,821,686 size=700x564
2026-12-02 16:05:14 UTC  CROP  P05 P05_c02.jpg scan_box=628,709,1000,903 size=700x365
2026-12-02 16:05:14 UTC  CROP  P05 P05_c03.jpg scan_box=842,527,1144,689 size=700x375
2026-12-02 16:05:14 UTC  CROP  P06 P06_c01.jpg scan_box=254,964,371,1038 size=700x443
2026-12-02 16:05:15 UTC  CROP  P07 P07_c01.jpg scan_box=739,929,1165,1072 size=700x235
2026-12-02 16:05:15 UTC  CROP  P08 P08_c01.jpg scan_box=443,1175,629,1325 size=700x565
2026-12-02 16:05:15 UTC  CROP  P09 P09_c01.jpg scan_box=235,1360,734,1472 size=700x157 on=page.jpg
2026-12-02 16:24:24 UTC  READINGS  places=10 letters=14 seen_sha256=33ef1245dfe004ca39080d9be1bf41f21361ae04902dfa0bf170dda1baccd513
2026-12-02 16:27:15 UTC  APPLY  places=10 changed=8 page_sha256=e3fd634689cba2e201caa204d919ff7e67fcddb084b57ce2422cb376f5d5acbf answers_sha256=abd38dda13ba0ace59029a8a85181f156658d770fc2180c670b882187dd085db unknown_commands=0
2026-12-02 16:27:15 UTC  DONE  all conditions hold
2026-12-02 16:28:12 UTC  DONE  all conditions hold
```
