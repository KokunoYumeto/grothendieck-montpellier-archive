# How the run worked: Q14_17_14_126

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q14_17_14_126

Page: cote 14, scan 126. Written by tools/done.py from out/progress.log, 2026-12-02 13:47:56 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 2 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 5 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

2 places listed.

| by choice | places |
|---|---|
| open | 2 |

| decided by | places |
|---|---|
| STROKE | 2 |

| confidence | places |
|---|---|
| low | 2 |

Flags (out/flags.tsv): 1.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 2 |

Changed without a close-up: none.

## The log

```
2026-12-02 13:39:21 UTC  PLACES  places=2 pictures=2 his=0 placed_by_map=2
2026-12-02 13:40:51 UTC  CROP  P01 P01_c01.jpg scan_box=362,78,540,181 size=700x405
2026-12-02 13:40:51 UTC  CROP  P02 P02_c01.jpg scan_box=391,732,797,877 size=700x250
2026-12-02 13:40:51 UTC  CROP  P02 P02_c02.jpg scan_box=997,1178,1667,1406 size=700x238
2026-12-02 13:40:51 UTC  CROP  P02 P02_c03.jpg scan_box=818,1404,1499,1727 size=700x332
2026-12-02 13:40:51 UTC  CROP  P02 P02_c04.jpg scan_box=987,1799,1667,2119 size=700x329
2026-12-02 13:41:57 UTC  READINGS  places=2 letters=4 seen_sha256=368f8498a233b64580ae1d05f41927589155c93e9a09c7062e19b9a1ed3b4ec5
2026-12-02 13:45:27 UTC  APPLY  places=2 changed=2 page_sha256=7d10c64d42c54b1d8c347a25e8c22baac5a51c0217293954197c59aa5bfbb101 answers_sha256=22682ce7cdb8df9f846ed2fb1d254ebbeab52228229038c8cef3d8eb8b7dd25f unknown_commands=0
2026-12-02 13:45:27 UTC  DONE  all conditions hold
2026-12-02 13:46:42 UTC  APPLY  places=2 changed=2 page_sha256=834a840d1647dfdd3db4f559b544e93d3c21dd0f816a341f5b4dcb8634463f5d answers_sha256=570bbdf12b35a7348ab941024988fc56d0943940d11adf2c8ebb2ec6d2d911f4 unknown_commands=0
2026-12-02 13:46:42 UTC  DONE  all conditions hold
2026-12-02 13:47:56 UTC  DONE  all conditions hold
```
