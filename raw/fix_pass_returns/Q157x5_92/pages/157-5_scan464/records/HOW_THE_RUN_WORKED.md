# How the run worked: Q157x5_92_157-5_464

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q157x5_92_157-5_464

Page: cote 157-5, scan 464. Written by tools/done.py from out/progress.log, 2026-12-03 16:04:28 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 10 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 14 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

10 places listed.

| by choice | places |
|---|---|
| mine | 7 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 2 |
| PAGE | 2 |
| SENSE | 1 |
| STROKE | 5 |

| confidence | places |
|---|---|
| high | 5 |
| low | 1 |
| medium | 4 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 8 |
| kept, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:53:06 UTC  PLACES  places=10 pictures=4 his=0 placed_by_map=15
2026-12-03 15:54:13 UTC  CROP  P02 P02_c01.jpg scan_box=934,89,1292,196 size=700x209
2026-12-03 15:54:13 UTC  CROP  P02 P02_c02.jpg scan_box=943,107,1078,196 size=700x461
2026-12-03 15:54:14 UTC  CROP  P03 P03_c01.jpg scan_box=399,360,1122,462 size=700x99
2026-12-03 15:54:14 UTC  CROP  P03 P03_c02.jpg scan_box=403,473,619,582 size=700x353
2026-12-03 15:54:15 UTC  CROP  P03 P03_c03.jpg scan_box=558,497,854,661 size=700x388
2026-12-03 15:54:15 UTC  CROP  P04 P04_c01.jpg scan_box=417,628,1167,738 size=700x103
2026-12-03 15:54:16 UTC  CROP  P04 P04_c02.jpg scan_box=255,736,546,826 size=700x216
2026-12-03 15:54:17 UTC  CROP  P06 P06_c01.jpg scan_box=204,810,727,955 size=700x194
2026-12-03 15:54:17 UTC  CROP  P07 P07_c01.jpg scan_box=1154,849,1425,967 size=700x305
2026-12-03 15:54:18 UTC  CROP  P09 P09_c01.jpg scan_box=922,1035,983,1098 size=678x700
2026-12-03 15:54:18 UTC  CROP  P11 P11_c01.jpg scan_box=894,1220,1389,1368 size=700x209
2026-12-03 15:54:19 UTC  CROP  P12 P12_c01.jpg scan_box=282,1452,582,1547 size=700x222
2026-12-03 15:54:20 UTC  CROP  P14 P14_c01.jpg scan_box=1403,1714,1525,1796 size=700x470
2026-12-03 15:54:20 UTC  CROP  P15 P15_c01.jpg scan_box=898,1953,1026,2066 size=700x618
2026-12-03 15:55:41 UTC  READINGS  places=10 letters=10 seen_sha256=ce806c100f4d3945627eddf273b39dfabc83a76ee36380be2abeef2d4763a53a
2026-12-03 16:00:23 UTC  APPLY  places=10 changed=8 page_sha256=7339cbd847cd97e51c2c54bf00be0b1fb1c320ad6237f137e0b4c98710c95649 answers_sha256=caf5d1f9766c98faa178e2f77d327f006b2b33ae49b0787aeeffb582733b91eb unknown_commands=0
2026-12-03 16:00:23 UTC  DONE  all conditions hold
2026-12-03 16:04:28 UTC  APPLY  places=10 changed=8 page_sha256=7339cbd847cd97e51c2c54bf00be0b1fb1c320ad6237f137e0b4c98710c95649 answers_sha256=caf5d1f9766c98faa178e2f77d327f006b2b33ae49b0787aeeffb582733b91eb unknown_commands=0
2026-12-03 16:04:28 UTC  DONE  all conditions hold
```
