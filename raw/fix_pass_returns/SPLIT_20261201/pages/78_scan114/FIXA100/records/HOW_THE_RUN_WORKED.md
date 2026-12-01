# How the run worked: FIXA100_78_114

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run FIXA100_78_114

Page: cote 78, scan 114. Written by tools/done.py from out/progress.log, 2026-12-01 15:48:53 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 1 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 3 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

1 places listed.

| by choice | places |
|---|---|
| mine | 1 |

| decided by | places |
|---|---|
| INK | 1 |

| confidence | places |
|---|---|
| high | 1 |

Flags (out/flags.tsv): 1.

## The log

```
2026-12-01 15:35:12 UTC  PLACES  places=1 pictures=1 his=0 placed_by_map=1
2026-12-01 15:35:35 UTC  CROP  P01 P01_c01.jpg scan_box=248,131,607,214 size=700x162
2026-12-01 15:35:35 UTC  CROP  P01 P01_c02.jpg scan_box=262,214,403,292 size=700x387
2026-12-01 15:35:35 UTC  CROP  P01 P01_c03.jpg scan_box=463,210,867,291 size=700x140
2026-12-01 15:35:47 UTC  READINGS  places=1 letters=2 seen_sha256=cb0a6abd57f9f84180d9411fd2e87b641d82707bfd9c48ad5d836055b2df15b1
2026-12-01 15:36:23 UTC  APPLY  places=1 changed=1 page_sha256=1115bc5feb753be00654831cd26357e240279f0348fc4179fd3dd5dbd8b3dee3 answers_sha256=b1ccc9e9a149201ecc729d616fc5562cb438384e32b5f130581624c50d940d58 unknown_commands=0
2026-12-01 15:36:24 UTC  DONE  all conditions hold
2026-12-01 15:45:57 UTC  DONE  all conditions hold
2026-12-01 15:48:53 UTC  DONE  all conditions hold
```
