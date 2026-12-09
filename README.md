# Ambient Box

Drone, pad, atmos and noise layers in any key, for playing along with guitar. A phone-first web app that works offline
and can be added to the Home Screen: https://kalebwf.github.io/ambient-box/

The screen shows the chord ring (the key's notes, the chord now and the way to the next one) and the four layers.
Seven pages of knobs: Home (levels, tempo, drift speed, reverb, volume), Drone, Pad, Atmos, Noise, Space (reverb and delay)
and Motion (how far each layer drifts, how often it comes and goes). Play / Hold / Next / Save, scenes and four slots,
and one octave of keys for the key.

## Use on the phone

Open the link in Safari, tap Begin, then Share → Add to Home Screen. The ring/silent switch doesn't mute it.
Drag a knob up or right to turn it; double-tap it for the scene's value. Hold any button to see what it does;
hold Save for 1.5 s to put the scene back. Keep **Awake** on (Home page) so the screen stays on while it plays.

## Build and publish

```
./build.sh                      # src/ -> dist/, with the offline cache named after the build
python3 tools/make_icons.py     # only to redraw the icons
```

`dist/` is a static folder; it has to be served over HTTPS (or localhost) for the offline cache.
To update the live app, run `./build.sh` and push the contents of `dist/` to the `gh-pages` branch.
