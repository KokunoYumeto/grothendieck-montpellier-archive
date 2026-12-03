# How the run worked: Q46_03_46_067

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q46_03_46_067

Page: cote 46, scan 67. Written by tools/done.py from out/progress.log, 2026-12-03 16:00:06 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 4 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| a letter | 1 |
| open | 2 |

| decided by | places |
|---|---|
| INK | 1 |
| PAGE | 1 |
| SKELETON | 1 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 3 |

Changed without a close-up: none.

## The log

```
2026-12-03 15:43:42 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=4
2026-12-03 15:44:04 UTC  CROP  P01 P01_c01.jpg scan_box=1153,75,1270,142 size=700x401
2026-12-03 15:44:04 UTC  CROP  P02 P02_c01.jpg scan_box=1455,82,1583,148 size=700x361
2026-12-03 15:44:04 UTC  CROP  P04 P04_c01.jpg scan_box=598,237,785,332 size=700x356
2026-12-03 15:44:04 UTC  CROP  P04 P04_c02.jpg scan_box=807,236,1155,338 size=700x205
2026-12-03 15:45:39 UTC  READINGS  places=3 letters=5 seen_sha256=0d9e8336a73ea20fb7e37772280d821825a0268dcd662f150eeb2ce4c6b5afd6
2026-12-03 15:50:35 UTC  APPLY  places=3 changed=3 page_sha256=48bc2d79f6eefa8d4cded03012fdcd692e04a4b945af03867ee8f9cd335d88e9 answers_sha256=81b07f693facd2faa0844e4a103cf0f416d1a72d271d319b34b1ab8bd11fdc6f unknown_commands=0
2026-12-03 15:50:36 UTC  DONE  all conditions hold
2026-12-03 16:00:06 UTC  DONE  all conditions hold
```
