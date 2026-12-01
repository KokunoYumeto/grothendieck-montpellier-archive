# How the run worked: FIXA60_83_027

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA60_83_027

Page: cote 83, scan 27. Written by tools/done.py from out/progress.log, 2026-12-01 15:43:22 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 4 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 12 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

4 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 3 |

| decided by | places |
|---|---|
| INK | 1 |
| SKELETON | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## The log

```
2026-12-01 15:27:11 UTC  PLACES  places=4 pictures=1 his=0 placed_by_map=1
2026-12-01 15:27:47 UTC  CROP  P01 P01_c01.jpg scan_box=770,2099,1206,2239 size=700x225 on=G01
2026-12-01 15:27:47 UTC  CROP  P01 P01_c02.jpg scan_box=151,1905,1153,2048 size=700x100 on=G01
2026-12-01 15:27:47 UTC  CROP  P01 P01_c03.jpg scan_box=593,1366,1117,1759 size=700x525 on=G01
2026-12-01 15:27:47 UTC  CROP  P01 P01_c04.jpg scan_box=488,1377,611,1779 size=214x700 on=G01
2026-12-01 15:27:47 UTC  CROP  P01 P01_c05.jpg scan_box=699,975,1051,1131 size=700x310 on=G01
2026-12-01 15:27:47 UTC  CROP  P01 P01_c06.jpg scan_box=342,670,1231,928 size=700x203 on=G01
2026-12-01 15:27:47 UTC  CROP  P01 P01_c07.jpg scan_box=26,550,906,691 size=700x112 on=G01
2026-12-01 15:27:47 UTC  CROP  P01 P01_c08.jpg scan_box=499,224,1231,540 size=700x302 on=G01
2026-12-01 15:27:47 UTC  CROP  P01 P01_c09.jpg scan_box=177,128,1202,253 size=700x85 on=G01
2026-12-01 15:27:47 UTC  CROP  P03 P03_c01.jpg scan_box=11,1450,422,1784 size=700x569 on=G01
2026-12-01 15:27:47 UTC  CROP  P04 P04_c01.jpg scan_box=11,244,453,560 size=700x500 on=G01
2026-12-01 15:27:47 UTC  CROP  P05 P05_c01.jpg scan_box=1241,24,1664,211 size=700x309 on=G01
2026-12-01 15:28:16 UTC  READINGS  places=4 letters=8 seen_sha256=3061d0a50a5d93d2b28eb45146ff2a18caf4115b07c23d9d78dc8682fa15ae53
2026-12-01 15:29:00 UTC  APPLY  places=4 changed=3 page_sha256=7c77e9ea5cdd7c5023ac5f372fd18f9b7b474a146e0fda010c0b34cab2c9239a answers_sha256=4e21e2953cb248e8277ec48aade4e35ec18c9b9a56fad0029d8e666897420b5c unknown_commands=0
2026-12-01 15:29:01 UTC  DONE  all conditions hold
2026-12-01 15:41:13 UTC  DONE  all conditions hold
2026-12-01 15:43:22 UTC  DONE  all conditions hold
```
