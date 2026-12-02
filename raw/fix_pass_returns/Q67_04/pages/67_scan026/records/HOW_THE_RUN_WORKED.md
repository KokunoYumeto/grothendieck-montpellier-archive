# How the run worked: Q67_04_67_026

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_04_67_026

Page: cote 67, scan 26. Written by tools/done.py from out/progress.log, 2026-12-02 19:33:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 3 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 1 |
| crops refused (the page's crops used up) | 0 |

## Places

3 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 1 |

| decided by | places |
|---|---|
| PAGE | 1 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |

Changed without a close-up: none.

## The log

```
2026-12-02 19:28:32 UTC  PLACES  places=3 pictures=1 his=0 placed_by_map=4
2026-12-02 19:30:03 UTC  CROP  P01 P01_c01.jpg scan_box=693,1251,1189,1369 size=700x167 on=page.jpg
2026-12-02 19:30:04 UTC  CROP  P02 P02_c01.jpg scan_box=907,1035,1224,1251 size=700x477
2026-12-02 19:30:05 UTC  CROP  P02 P02_c02.jpg scan_box=699,1061,916,1248 size=700x603
2026-12-02 19:30:05 UTC  CROP  P03 P03_c01.jpg scan_box=1180,882,1473,1009 size=700x303 on=page.jpg
2026-12-02 19:30:06 UTC  CROP  P04 P04_c01.jpg scan_box=916,763,1218,868 size=700x243
2026-12-02 19:30:07 UTC  CROP  P04 P04_c02.jpg scan_box=591,765,843,873 size=700x300
2026-12-02 19:30:08 UTC  CROP  P04 P04_c03.jpg scan_box=201,762,521,891 size=700x282
2026-12-02 19:31:20 UTC  READINGS  places=3 letters=5 seen_sha256=bf1cc0d8a6fb801c08b8f6f61bf357b25a19336476342efde26b84f58a46f9d6
2026-12-02 19:32:08 UTC  CROP  X01 X01_c01.jpg scan_box=1006,891,1343,1018 size=700x264 on=page.jpg
2026-12-02 19:33:31 UTC  APPLY  places=3 changed=4 page_sha256=74b1c615ddf25bbcd7c44dd8b192f1fd8e289f463ef661a3f5a3cfc8b0f4fd68 answers_sha256=567364df22f3bbafdc4e3dcfb57cebf36c65895a1c42f65219503b5f9be86997 unknown_commands=0
2026-12-02 19:33:31 UTC  DONE  all conditions hold
```
