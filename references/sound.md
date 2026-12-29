# Sound
`sfx.py` synthesizes everything, so nothing needs downloading. To use real samples, put files in a folder named whoosh, impact, pop, click, tick, riser, shimmer (.wav/.mp3/.ogg) and pass `--sfx-library`. A file named `key` replaces typing.

| Event | Sound | Timing | Level vs voice |
|---|---|---|---|
| Scene change | whoosh | starts 0.22 s before the cut | -10 dB |
| Headline lands | impact | on the frame | -8 dB |
| Typing | key, varied | per character | -18 dB |
| Button | click | on press | -10 dB |
| Card appears | pop | per card | -12 dB |
| Counter | tick | during count | -20 dB |
| Before a reveal | riser | ends on the reveal | -14 dB |
| Logo | shimmer + impact | as wordmark appears | -12 dB |

Levels are targets for mixing by hand. Master: -14 LUFS, true peak -1.5 dB (one of the references peaks above 0 dB; don't copy that). Duck the bed under speech.

## Free sources (check each file's licence)
- Kenney (kenney.nl): CC0, UI clicks and impacts.
- Freesound: filter to CC0; CC-BY needs credit, CC-BY-NC is not for commercial work.
- Pixabay and Mixkit: free commercial use under their own licences; no reselling files on their own.
- Sonniss GDC bundles: large royalty-free packs.
Do not commit downloaded samples to a public repo unless the licence allows redistribution.
