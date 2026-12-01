# How the run worked: N34_02_34_034

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run N34_02_34_034

Page: cote 34, scan 34. Written by tools/done.py from out/progress.log, 2026-12-01 18:05:25 UTC.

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
| a letter | 6 |
| mine | 1 |

| decided by | places |
|---|---|
| SKELETON | 2 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 7 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 18:01:35 UTC  PLACES  places=7 pictures=1 his=0 placed_by_map=8
2026-12-01 18:02:09 UTC  CROP  P06 P06_c01.jpg scan_box=313,697,456,770 size=700x357
2026-12-01 18:02:09 UTC  CROP  P07 P07_c01.jpg scan_box=327,780,508,849 size=700x267
2026-12-01 18:02:09 UTC  CROP  P09 P09_c01.jpg scan_box=460,914,888,994 size=700x131
2026-12-01 18:02:10 UTC  CROP  P10 P10_c01.jpg scan_box=909,894,997,960 size=700x525
2026-12-01 18:02:10 UTC  CROP  P11 P11_c01.jpg scan_box=1025,884,1095,958 size=662x700
2026-12-01 18:02:10 UTC  CROP  P12 P12_c01.jpg scan_box=1088,893,1287,978 size=700x299
2026-12-01 18:02:11 UTC  CROP  P12 P12_c02.jpg scan_box=1251,959,1473,1046 size=700x274
2026-12-01 18:02:11 UTC  CROP  P13 P13_c01.jpg scan_box=1219,1036,1406,1132 size=700x359
2026-12-01 18:02:11 UTC  CROP  P13 P13_c02.jpg scan_box=1404,1041,1548,1129 size=700x428
2026-12-01 18:02:13 UTC  CROP  P08 P08_c01.jpg scan_box=969,791,1120,878 size=700x403
2026-12-01 18:02:31 UTC  READINGS  places=7 letters=14 seen_sha256=1bcd4e736ec8c0fc011d9ab694c0e78ddc7bbc86fbbcfc56c83357116b150630
2026-12-01 18:03:56 UTC  APPLY  places=7 changed=1 page_sha256=8fb31fbe98d7e2b14f9bb276cc50cb362f1f42d9412f7cc7e3f7f75f8b795831 answers_sha256=a14eef02594208b565c4f9ac73d3ac9a8a7393bc1ef3424f81e660213f8181fc unknown_commands=0
2026-12-01 18:03:56 UTC  DONE  all conditions hold
2026-12-01 18:05:25 UTC  DONE  all conditions hold
```
