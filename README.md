[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/thanhvu261090/makefun-u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/thanhvu261090/makefun-u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

# The One Reply That Ends Any Group-Chat Argument

A single deadpan, mock-official reply (21 words, one line) that adjourns any heated group-chat argument until snacks arrive, someone apologises first, and everyone remembers the chat was originally just choosing a restaurant.

## Entry

> Official notice: this argument is now adjourned until someone brings snacks, apologises first, and remembers we were originally choosing a restaurant.

## How to run

```bash
MAKEFUN_OUTPUT_DIR=/tmp/groupchat-reply-test python3 -P -s main.py
```

This writes the one-line entry to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`) and prints it to stdout. Standard library only; no dependencies.

The reply works because it never takes a side: it reframes the fight as a formal meeting, sets three harmless conditions for resuming, and reminds everyone how small the original decision was.
