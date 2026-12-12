# Urithiru V14 rendering tools

Use these Blender scripts to render the 14 still views or the four camera moves, and to experiment with the dusk palette. The architecture and materials are stored in the full release model. The scripts require that model and run with Blender's bundled Python.

## First render

1. Download the full **Urithiru_V14.blend** file from the release. Extract it first if the download is an archive.
2. Put it alongside the `scripts` folder. Open a terminal in that parent folder.
3. Use Blender 5.2 LTS. The examples assume the `blender` command is on your PATH. A full path to Blender's executable also works.
4. Check the cameras, then try a small still of the tower above the Oathgates.

```sh
blender -b Urithiru_V14.blend --python-exit-code 1 -P scripts/render.py -- --list
blender -b Urithiru_V14.blend --python-exit-code 1 -P scripts/render.py -- --views 06 --scale 25 --samples 8 --out preview
```

The second command writes `preview/06_lastlight.png` at 960 × 540. The scripts leave the .blend file on disk unchanged and stop if any target PNG already exists. Pass `--overwrite` to replace those images deliberately.

## Stills

Choose one or more view numbers or use `all`. The camera's `resolution` property supplies the full image dimensions. The default settings use Cycles with CPU rendering, up to 112 samples, adaptive sampling and denoising. For GPU rendering, configure a supported device in Blender's Cycles preferences first and pass `--device gpu`.

```sh
blender -b Urithiru_V14.blend --python-exit-code 1 -P scripts/render.py -- --views 04 08 09 --out selection
blender -b Urithiru_V14.blend --python-exit-code 1 -P scripts/render.py -- --views all --out stills
```

| Views | Subject |
| --- | --- |
| 01–05 | East, south, west, northwest and southeast |
| 06–10 | Last light, gardens, west portal, bridges and east window |
| 11–14 | Approach, market, lanterns and crown |

## Flight

Frame ranges include both endpoints. The full 20 seconds comprise 480 frames at 24 fps. EEVEE renders the animation at 1920 × 1080 with eight samples and simplified local shadows. Reflections and indirect light can differ from the Cycles stills. Allow several gigabytes for a full PNG sequence.

```sh
blender -b Urithiru_V14.blend --python-exit-code 1 -P scripts/render.py -- --frames 308 309 --scale 25 --out gate
blender -b Urithiru_V14.blend --python-exit-code 1 -P scripts/render.py -- --frames 1 480 --out frames
```

| Frames | Camera move |
| --- | --- |
| 001–108 | Orbit over the Oathgates |
| 109–198 | Descend towards the terrace gardens |
| 199–378 | Pass through the west gate into the Grand Avenue |
| 379–480 | Rise along the east window |

The result is a sequence of numbered PNGs, starting at the requested frame number. For a single frame, pass the same number twice. If EEVEE is unavailable on your system, try `--engine cycles`. Use `--engine eevee` for a faster still preview on a compatible graphics card.

## Change the shot or the light

By default the script uses the lighting and animation saved in the model.

- [cinematography.py](cinematography.py) describes the four paths in metres. Each function maps a time from 0 to 1 to a camera position, look target and focal length in millimetres. Edit a path and pass `--rebuild-flight` to regenerate the motion in memory. Cuts use constant interpolation between takes.
- [twilight.py](twilight.py) sets the directional lights, interior fills, luminous materials, two sky gradients and bloom on the existing scene. Edit the values and pass `--twilight` to apply the preset. It assumes the release model's node names and layout.

```sh
blender -b Urithiru_V14.blend --python-exit-code 1 -P scripts/render.py -- --frames 379 379 --rebuild-flight --twilight --scale 25 --out experiment
```

The original paths reproduce all 3,840 stored values for position, quaternion rotation and focal length. Tested in Blender 5.2.1 LTS with the standalone release file.

## Build the lightweight exterior

Use a new destination filename in an existing directory. Run this in a fresh background Blender process with the unmodified release scene. The exporter simplifies ridge meshes in memory and leaves the source file on disk untouched.

```sh
blender -b --disable-autoexec Urithiru_V14.blend --python-exit-code 1 -P scripts/build_web.py -- Urithiru_V14_Web.glb
```

[build_web.py](build_web.py) creates a self-contained binary glTF 2.0 model in metres. It keeps the tower, Oathgates, terrace gardens, western portal, eastern glazing and both mountain ridges. Simplified materials use vertex colours and emissive accents. The web model omits the full floor interiors, stairs, crowd, camera animation and studio lighting. The reference export contains 992,208 triangles in seven meshes.

## Inspect the geometry on paper

[tower_study.py](tower_study.py) is a separate Python 3 tool with no Blender dependency. It calculates the idealised tower envelope and can redraw the diagram used in the [research notes](../RESEARCH.md).

```sh
python scripts/tower_study.py
python scripts/tower_study.py --svg layout.svg
```
