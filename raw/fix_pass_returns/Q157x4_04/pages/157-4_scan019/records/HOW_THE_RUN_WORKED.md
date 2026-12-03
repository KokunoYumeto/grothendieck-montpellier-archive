# How the run worked: Q157x4_04_157-4_019

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_04_157-4_019

Page: cote 157-4, scan 19. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:47 UTC.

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
| mine | 6 |
| open | 4 |

| decided by | places |
|---|---|
| INK | 1 |
| SENSE | 3 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 10 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:39:53 UTC  PLACES  places=10 pictures=5 his=0 placed_by_map=15
2026-12-03 15:41:10 UTC  CROP  P02 P02_c01.jpg scan_box=1105,256,1219,312 size=700x344
2026-12-03 15:41:10 UTC  CROP  P03 P03_c01.jpg scan_box=836,320,982,389 size=700x331
2026-12-03 15:41:10 UTC  CROP  P04 P04_c01.jpg scan_box=1071,337,1157,385 size=700x391
2026-12-03 15:41:11 UTC  CROP  P08 P08_c01.jpg scan_box=1064,654,1358,753 size=700x236
2026-12-03 15:41:11 UTC  CROP  P09 P09_c01.jpg scan_box=1341,699,1519,779 size=700x315
2026-12-03 15:41:11 UTC  CROP  P09 P09_c02.jpg scan_box=238,819,633,917 size=700x174
2026-12-03 15:41:11 UTC  CROP  P10 P10_c01.jpg scan_box=1151,850,1294,948 size=700x480
2026-12-03 15:41:12 UTC  CROP  P11 P11_c01.jpg scan_box=1098,935,1340,1011 size=700x220
2026-12-03 15:41:12 UTC  CROP  P12 P12_c01.jpg scan_box=818,1394,1228,1492 size=700x167
2026-12-03 15:41:13 UTC  CROP  P13 P13_c01.jpg scan_box=880,1505,1206,1578 size=700x157
2026-12-03 15:41:13 UTC  CROP  P16 P16_c01.jpg scan_box=7,474,395,997 size=519x700 on=page.jpg
2026-12-03 15:41:13 UTC  CROP  P16 P16_c02.jpg scan_box=215,303,602,682 size=700x686 on=page.jpg
2026-12-03 15:44:05 UTC  READINGS  places=10 letters=10 seen_sha256=594cd4c52a4e879bbc4f2d40354bb9e77ca2646af5540e5bdd61b5a8b457197a
2026-12-03 15:47:27 UTC  CROP  X01 X01_c01.jpg scan_box=1155,2109,1535,2229 size=700x221 on=page.jpg
2026-12-03 15:48:56 UTC  APPLY  places=10 changed=10 page_sha256=b8858feec44784bd2225cb505ccf221278b7113e62847cc9d72253ebcfb66296 answers_sha256=f4abb8ca47c9eae0399dfe4e6879318b40f60b1ca6ba2cc38a82667611572741 unknown_commands=0
2026-12-03 15:48:56 UTC  DONE  all conditions hold
2026-12-03 16:04:47 UTC  DONE  all conditions hold
```
