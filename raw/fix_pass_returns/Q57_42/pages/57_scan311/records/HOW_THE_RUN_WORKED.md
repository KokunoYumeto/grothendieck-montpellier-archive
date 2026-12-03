# How the run worked: Q57_42_57_311

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q57_42_57_311

Page: cote 57, scan 311. Written by tools/done.py from out/progress.log, 2026-12-03 18:14:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 6 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| a letter | 3 |
| mine | 1 |
| open | 1 |

| decided by | places |
|---|---|
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 4 |
| medium | 1 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |
| kept, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 18:11:25 UTC  PLACES  places=5 pictures=2 his=0 placed_by_map=7
2026-12-03 18:12:03 UTC  CROP  P02 P02_c01.jpg scan_box=486,82,642,140 size=700x260
2026-12-03 18:12:04 UTC  CROP  P05 P05_c01.jpg scan_box=595,294,769,426 size=700x531
2026-12-03 18:12:04 UTC  CROP  P06 P06_c01.jpg scan_box=569,537,776,635 size=700x331
2026-12-03 18:12:04 UTC  CROP  P07 P07_c01.jpg scan_box=1196,519,1337,616 size=700x482
2026-12-03 18:12:04 UTC  CROP  P08 P08_c01.jpg scan_box=1285,747,1666,1066 size=700x586 on=G02
2026-12-03 18:12:25 UTC  CROP  P05 P05_c02.jpg scan_box=1119,287,1587,392 size=700x157
2026-12-03 18:12:49 UTC  READINGS  places=5 letters=10 seen_sha256=36a70743b2390cf91151a9aef9c9a8263de6da4576eed75daab65da3ec0de01d
2026-12-03 18:13:27 UTC  CROP  P05 P05_c03.jpg scan_box=463,168,572,266 size=700x629
2026-12-03 18:13:27 UTC  CROP  X01 X01_c01.jpg scan_box=11,2054,137,2143 size=700x494 on=page.jpg
2026-12-03 18:14:32 UTC  APPLY  places=5 changed=2 page_sha256=8aca9732fdc9801b559ba80468bcac515929e47df00cc10175de4ea4c724f4d5 answers_sha256=ff010ce9333722587494736e0bc7a4ee88aa2a26c2c83b4cc48bac9b6fac480f unknown_commands=0
2026-12-03 18:14:32 UTC  DONE  all conditions hold
```
