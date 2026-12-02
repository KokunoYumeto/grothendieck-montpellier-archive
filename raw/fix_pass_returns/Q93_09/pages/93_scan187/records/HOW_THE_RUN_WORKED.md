# How the run worked: Q93_09_93_187

Model and effort: GPT-6.2 Astra at reasoning effort max (ChatGPT Work), run Q93_09_93_187

Page: cote 93, scan 187. Written by tools/done.py from out/progress.log, 2026-12-02 12:13:03 UTC.

## Pictures

| step | pictures |
|---|---|
| given | page.jpg |
| step 1, cut by places.py | 5 place pictures, 0 `_his` pictures |
| step 2, cut with crop.py | 7 |
| steps 3 and 4, cut with crop.py | 0 |
| crops refused (the page's crops used up) | 0 |

## Places

5 places listed.

| by choice | places |
|---|---|
| mine | 2 |
| open | 3 |

| decided by | places |
|---|---|
| PAGE | 2 |
| SENSE | 1 |
| SKELETON | 1 |
| STROKE | 1 |

| confidence | places |
|---|---|
| high | 1 |
| low | 1 |
| medium | 3 |

Flags (out/flags.tsv): 0.

## Close-ups by place (out/changes.tsv, column zoom)

| places | count |
|---|---|
| changed, on a close-up | 4 |
| kept, on a close-up | 1 |

Changed without a close-up: none.

## The log

```
2026-12-02 11:48:22 UTC  PLACES  places=5 pictures=3 his=0 placed_by_map=5
2026-12-02 11:49:54 UTC  CROP  P01 P01_c01.jpg scan_box=1030,1738,1406,2056 size=700x592 on=G03
2026-12-02 11:49:55 UTC  CROP  P02 P02_c01.jpg scan_box=921,1534,1164,1708 size=700x501 on=G03
2026-12-02 11:49:55 UTC  CROP  P03 P03_c01.jpg scan_box=419,1329,1076,1479 size=700x160 on=G03
2026-12-02 11:49:56 UTC  CROP  P04 P04_c01.jpg scan_box=867,899,1222,1152 size=700x499 on=G03
2026-12-02 11:49:56 UTC  CROP  P05 P05_c01.jpg scan_box=248,274,686,378 size=700x166 on=G02
2026-12-02 11:49:56 UTC  CROP  P05 P05_c02.jpg scan_box=177,70,671,266 size=700x278 on=G01
2026-12-02 11:50:43 UTC  CROP  P01 P01_c02.jpg scan_box=1161,1957,1260,2045 size=700x622 on=G03
2026-12-02 11:51:18 UTC  READINGS  places=5 letters=10 seen_sha256=0702b65b285e238dbdd8f7ab084450ae323b6f0a2be59dd0aae2d1d9dc5b6bc0
2026-12-02 11:55:10 UTC  APPLY  places=5 changed=4 page_sha256=5910eac05368c5b2d76186613da3d3acbf8fe92ca87cc8923b9a7bee1265764f answers_sha256=ecf7094b448abede92b1cea6b66d161ede7d91e7ac1dd5ef9f54bf8976882be8 unknown_commands=0
2026-12-02 11:55:10 UTC  DONE  all conditions hold
2026-12-02 12:12:15 UTC  APPLY  places=5 changed=4 page_sha256=0281bf52e9b001bb846857de997c28f2ffe83aa7e30301e388152dd2de9eac51 answers_sha256=66974eb381f24abca58c2ca86217888de88bc47da538aa396004061448e6224e unknown_commands=0
2026-12-02 12:12:16 UTC  DONE  all conditions hold
2026-12-02 12:13:03 UTC  DONE  all conditions hold
```
