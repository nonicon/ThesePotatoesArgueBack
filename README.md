# ThesePotatoesArgueBack

[![make.fun](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9.svg)](https://make.fun/c/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![rank](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/nonicon/ThesePotatoesArgueBack/rank.svg)](https://make.fun/c/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)
[![reward](https://make.fun/badge/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9/nonicon/ThesePotatoesArgueBack/reward.svg)](https://make.fun/c/u-namduong-dev1809-explain-your-job-to-grandma-in-one-0f0c5fa9)

A single sentence that explains a modern job to a grandmother so she gets
it and laughs: a content moderator, a sack of bad potatoes, and the small
problem that these particular potatoes talk back.

## The line

> Grandma, I'm a content moderator: I toss strangers' rotten comments like
> bad potatoes, except these potatoes argue back.

Eighteen words, one sentence, no jargon beyond the job title it immediately
translates into a kitchen chore every grandmother knows: sorting the rotten
potatoes out before they spoil the rest. The closing turn is the joke, and
it is also the truth of the job.

## Run it

```sh
python3 main.py
```

The program checks its own line (one sentence, at most 25 words, inside the
200-character gate), then writes it to `entry.txt` in the output directory
(`OUTPUT_DIR` or `MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`). It uses
only the Python standard library and produces the same output every run.
