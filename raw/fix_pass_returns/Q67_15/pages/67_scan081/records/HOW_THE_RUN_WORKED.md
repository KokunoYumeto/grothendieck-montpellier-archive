# How the run worked: Q67_15_67_081

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q67_15_67_081

Page: cote 67, scan 81. Written by tools/done.py from out/progress.log, 2026-12-02 12:07:31 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 9 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 10 |
| steps 3 and 4, cut with crop.py | 2 |
| crops refused (the page's crops used up) | 0 |

## Places

9 places listed.

| by choice | places |
|---|---|
| a letter | 6 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 3 |
| SKELETON | 4 |
| STROKE | 2 |

| confidence | places |
|---|---|
| high | 6 |
| low | 1 |
| medium | 2 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| changed, without a close-up | 2 |
| kept, on a close-up | 2 |
| kept, without a close-up | 3 |

Changed without a close-up: P05 (none (G03 x0.78)), X01 (none (G03 x0.78)).

## The log

```
2026-12-02 11:23:04 UTC  PLACES  places=9 pictures=4 his=0 placed_by_map=9
2026-12-02 11:24:04 UTC  CROP  P01 P01_c01.jpg scan_box=690,150,1100,225 size=700x128
2026-12-02 11:24:05 UTC  CROP  P01 P01_c02.jpg scan_box=768,483,1108,595 size=700x231
2026-12-02 11:24:05 UTC  CROP  P01 P01_c03.jpg scan_box=1159,359,1687,519 size=700x212 on=page.jpg
2026-12-02 11:24:05 UTC  CROP  P04 P04_c01.jpg scan_box=936,1422,1116,1545 size=700x478
2026-12-02 11:24:05 UTC  CROP  P09 P09_c01.jpg scan_box=1493,2178,1591,2246 size=700x486
2026-12-02 11:24:05 UTC  CROP  P02 P02_c01.jpg scan_box=1078,860,1368,964 size=700x251
2026-12-02 11:24:05 UTC  CROP  P06 P06_c01.jpg scan_box=811,1711,1084,1815 size=700x267
2026-12-02 11:24:06 UTC  CROP  P01 P01_c04.jpg scan_box=1014,19,1566,144 size=700x159
2026-12-02 11:24:35 UTC  CROP  P04 P04_c02.jpg scan_box=315,1449,759,1582 size=700x210
2026-12-02 11:24:35 UTC  CROP  P01 P01_c05.jpg scan_box=1135,283,1687,380 size=700x123 on=page.jpg
2026-12-02 11:26:18 UTC  READINGS  places=9 letters=18 seen_sha256=f2115f544a83f10265613c7da0b9de3f0f4178243c2dc0233cb3a2d004a3f021
2026-12-02 11:27:36 UTC  CROP  P01 P01_c06.jpg scan_box=996,283,1268,389 size=700x273
2026-12-02 11:30:04 UTC  APPLY  places=9 changed=6 page_sha256=5e206489acedabf8b7db34411648f3105bbed010528ed6c46b28410f386e4849 answers_sha256=56ff168ead114625a3474b864268d4a9ea5aabe1dc4bfbc6914d5d9fa9a85860 unknown_commands=0
2026-12-02 11:30:05 UTC  DONE-NOT-YET  1 missing
2026-12-02 11:30:21 UTC  CROP  X02 X02_c01.jpg scan_box=276,2099,518,2202 size=700x298 on=G04
2026-12-02 11:30:36 UTC  APPLY  places=9 changed=6 page_sha256=5e206489acedabf8b7db34411648f3105bbed010528ed6c46b28410f386e4849 answers_sha256=6248c63d293ae015df531fe60a7310bd490e61da172b29190cace21ee8946a95 unknown_commands=0
2026-12-02 11:30:36 UTC  DONE  all conditions hold
2026-12-02 12:07:31 UTC  DONE  all conditions hold
```
