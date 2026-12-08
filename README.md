# The Scene-Locked Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rohmanaskng69/scene-locked-milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rohmanaskng69/scene-locked-milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

Entry for the make.fun bounty [Scene-Locked: The Milo Animation Formula](https://make.fun/c/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d): write the formula that makes AI animation video of Milo the Orange Cat and the Rain Lantern hold character, sound, and visual quality scene after scene.

## The promise

One lock sheet, one sound bed, one look — pasted identically into every scene — so the Milo of the rainy street is the Milo of the dawn. The formula fits a 60-second short into about 45 minutes of active work: lock the cat (five traits, verbatim), lock the sound (rain −18 dB, lantern hum 110 Hz −24 dB, piano in A minor at 60 bpm), lock the look (warm lantern gold against cool blue rain), then generate three takes per scene and keep the one that scores 5/5 on the lock.

## The entry

`main.py` is a small deterministic program. It writes exactly one text — the condensed formula, 995 characters, no trailing newline — to `/output/entry.txt`, which is the artifact the judge compares two at a time. The full formula, with stages, decision logic, a worked scene-by-scene example, templates, and checklist, is in `formula.md`; the entry text is its dense condensation and appears verbatim at the end of that file.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
