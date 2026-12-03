# How the run worked: Q157x4_06_157-4_028

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x4_06_157-4_028

Page: cote 157-4, scan 28. Written by tools/done.py from out/progress.log, 2026-12-03 20:16:51 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 8 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 13 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

8 places listed.

| by choice | places |
|---|---|
| mine | 5 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 4 |

| confidence | places |
|---|---|
| high | 2 |
| low | 1 |
| medium | 5 |

Flags (out/flags.tsv): 2.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 7 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-03 20:10:16 UTC  PLACES  places=8 pictures=6 his=0 placed_by_map=16
2026-12-03 20:10:28 UTC  CROP  P06 P06_c01.jpg scan_box=1432,330,1665,402 size=700x216
2026-12-03 20:10:28 UTC  CROP  P07 P07_c01.jpg scan_box=430,493,727,611 size=700x278
2026-12-03 20:10:28 UTC  CROP  P07 P07_c02.jpg scan_box=957,461,1292,585 size=700x259
2026-12-03 20:10:28 UTC  CROP  P07 P07_c03.jpg scan_box=478,608,741,720 size=700x298
2026-12-03 20:10:29 UTC  CROP  P07 P07_c04.jpg scan_box=1027,592,1278,697 size=700x293
2026-12-03 20:10:29 UTC  CROP  P09 P09_c01.jpg scan_box=703,789,967,953 size=700x435
2026-12-03 20:10:29 UTC  CROP  P09 P09_c02.jpg scan_box=868,1054,1124,1181 size=700x347
2026-12-03 20:10:29 UTC  CROP  P11 P11_c01.jpg scan_box=1418,1614,1651,1716 size=700x306
2026-12-03 20:10:29 UTC  CROP  P12 P12_c01.jpg scan_box=1041,1710,1320,1798 size=700x221
2026-12-03 20:10:29 UTC  CROP  P15 P15_c01.jpg scan_box=763,1989,1363,2101 size=700x131
2026-12-03 20:10:29 UTC  CROP  P16 P16_c01.jpg scan_box=439,2200,759,2296 size=700x210
2026-12-03 20:10:29 UTC  CROP  P17 P17_c01.jpg scan_box=0,625,470,1219 size=554x700 on=page.jpg
2026-12-03 20:10:29 UTC  CROP  P17 P17_c02.jpg scan_box=35,852,438,1199 size=700x603 on=page.jpg
2026-12-03 20:10:51 UTC  READINGS  places=8 letters=8 seen_sha256=60273bde67e199d1b733b84af492dff82c56e1f005d92a0839a57897c4976339
2026-12-03 20:11:40 UTC  APPLY  places=8 changed=7 page_sha256=cab17a4783bdbc8c90036e82bfe00e6ffc735b1e6e2334a7ed1335d57c111ce7 answers_sha256=78e5a74e046a7e68c68ca1c2124bec39fbf5656fd1e1361ae289c515d1c402e8 unknown_commands=0
2026-12-03 20:11:40 UTC  DONE  all conditions hold
2026-12-03 20:16:51 UTC  DONE  all conditions hold
```
