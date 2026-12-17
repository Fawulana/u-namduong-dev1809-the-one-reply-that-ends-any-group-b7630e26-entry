[![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/c/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Fawulana/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26-entry/rank.svg)](https://make.fun/c/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Fawulana/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26-entry/reward.svg)](https://make.fun/c/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

# The One Reply That Ends Any Group-Chat Argument

A single deadpan, mock-official ruling that ends a heated group chat by
making silence the only winning move: whoever types next loses, and the
loser's punishment is reading the entire thread aloud, calmly, including
their own messages. It works on any topic, in any chat — family, friends,
or coworkers — because it never takes a side in the argument itself.

`main.py` is deterministic, offline, and standard-library only. It writes
the one message to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR`, or `/output` when that variable is unset, creating
the directory if needed.

## Run

```sh
python3 -P -s main.py
# writes /output/entry.txt

MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py
# writes ./out/entry.txt
```
