# How the run worked: FIXS18_34_159

Model and effort: GPT-6.2 Sol at reasoning effort max (ChatGPT Work), run FIXS18_34_159

Page: cote 34, scan 159. Written by tools/done.py from out/progress.log, 2026-12-01 15:13:32 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 4 |
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 5 |
| SKELETON | 1 |
| STROKE | 3 |

| confidence | places |
|---|---|
| high | 4 |
| low | 3 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:11:46 UTC  PLACES  places=9 pictures=3 his=0 placed_by_map=8
2026-12-01 15:12:06 UTC  CROP  P01 P01_c01.jpg scan_box=504,49,746,107 size=700x168
2026-12-01 15:12:06 UTC  CROP  P04 P04_c01.jpg scan_box=250,445,506,524 size=700x216
2026-12-01 15:12:06 UTC  CROP  P05 P05_c01.jpg scan_box=750,466,1244,538 size=700x102
2026-12-01 15:12:06 UTC  CROP  P06 P06_c01.jpg scan_box=257,538,755,606 size=700x96
2026-12-01 15:12:06 UTC  CROP  P08 P08_c01.jpg scan_box=1094,603,1287,658 size=700x199
2026-12-01 15:12:06 UTC  CROP  P17 P17_c01.jpg scan_box=627,2025,955,2122 size=700x207
2026-12-01 15:12:06 UTC  CROP  P18 P18_c01.jpg scan_box=943,2013,1356,2084 size=700x120
2026-12-01 15:12:06 UTC  CROP  P19 P19_c01.jpg scan_box=1242,2015,1443,2072 size=700x199
2026-12-01 15:12:06 UTC  CROP  P20 P20_c01.jpg scan_box=49,1826,225,1953 size=700x505 on=page.jpg
2026-12-01 15:12:30 UTC  CROP  P05 P05_c02.jpg scan_box=956,473,1029,509 size=700x345
2026-12-01 15:12:30 UTC  CROP  P08 P08_c02.jpg scan_box=1109,612,1264,641 size=700x131
2026-12-01 15:12:30 UTC  CROP  P04 P04_c02.jpg scan_box=412,443,542,499 size=700x302
2026-12-01 15:12:32 UTC  READINGS  places=9 letters=16 seen_sha256=9fbf60acb5b35c2448f6acea295f6a99332a7126eee5d86e1569a795701a86d8
2026-12-01 15:13:31 UTC  APPLY  places=9 changed=5 page_sha256=1a493f090cb7dd4784c86de7848e0d3ea17c70302811b50d78dc5d3840aaaf75 answers_sha256=8c46006b53625056a5294317993c9f4ef52b4ea5fa304a664c5b165813a09eca unknown_commands=0
2026-12-01 15:13:32 UTC  DONE  all conditions hold
```
