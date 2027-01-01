# Urithiru at dusk

**[Explore the interactive gallery](https://tsubasawolfy.github.io/urithiru-at-dusk/) · [Download V19](https://github.com/tsubasawolfy/urithiru-at-dusk/releases/tag/v19.0) · [Read the architectural study](RESEARCH.md)**

[![Urithiru from the northwest, rising above a sea of clouds with ten Oathgates on the western plateau](previews/v19/01_sea.jpg)](https://tsubasawolfy.github.io/urithiru-at-dusk/#film)

An unofficial Blender study of the tower city in Brandon Sanderson’s *The Stormlight Archive*. The views show locations through *Rhythm of War*. The linked research may contain further spoilers.

## Above the clouds · V19

Why does Urithiru look almost round from above, yet so narrow from the east? In this reconstruction, each of the ten tiers has a different center. The uppermost wall follows four fifths of a circle. On the far side, two rounded wings rise to the eighth tier, with a blue window between them.

| From the southwest | From the eastern pass |
| --- | --- |
| [![Sunlight on the curved terraces and projecting stone supports](previews/v19/02_haven.jpg)](https://tsubasawolfy.github.io/urithiru-at-dusk/#plates) | [![The two rounded wings and tall blue window between the ridges](previews/v19/06_opal.jpg)](https://tsubasawolfy.github.io/urithiru-at-dusk/#plates) |

[Watch the 20-second flight](https://tsubasawolfy.github.io/urithiru-at-dusk/#film) from the Oathgates to the gardens, through the west gate and out to the eastern glass. The camera follows the same path as V14. [Play both versions together](https://tsubasawolfy.github.io/urithiru-at-dusk/#compare) and drag the divider to see how the new stonework, mountains and light change the view.

### Around the second tier

[![Curved beds of crops, water channels and turquoise domes on the second terrace](previews/v19/03_terraces.jpg)](https://tsubasawolfy.github.io/urithiru-at-dusk/#plates)

The fields follow the curve of the tower. Look for the people beside the pavilions. The scene places 1,880 residents across the city to give a sense of scale.

### Inside the Grand Avenue

[![A flat bridge with blue and gold panels above the galleries of the Grand Avenue](previews/v19/05_avenue.jpg)](https://tsubasawolfy.github.io/urithiru-at-dusk/#plates)

Twenty-four level bridges cross the avenue. In the [gallery](https://tsubasawolfy.github.io/urithiru-at-dusk/#plates), open **05** and press **M**. Select the bridge underside, then the blue glass. One point is 36 m from the camera and the other is almost 476 m away. All 40 markers use measurements from the model.

### The Oathgate plaza

[![Ten paths radiate from a stone rosette towards circular Oathgates above the clouds](previews/v19/09_overlook.jpg)](https://tsubasawolfy.github.io/urithiru-at-dusk/#plates)

Each of the ten platforms has a small domed control building at its center. The city rises about 823 m above the plaza. The new rock shelf drops into low clouds, with four ranges of mountains beyond. The wider landscape and the height of the clouds are artistic choices.

## Download the scene and artwork

| [V19 release](https://github.com/tsubasawolfy/urithiru-at-dusk/releases/tag/v19.0) | Contents |
| --- | --- |
| [Editable Blender scene](https://github.com/tsubasawolfy/urithiru-at-dusk/releases/download/v19.0/Urithiru_V19.blend) | Full city, mountains, cloud layers, packed sky, ten new still cameras and a 480-frame camera flight |
| [Ten full-resolution PNGs](https://github.com/tsubasawolfy/urithiru-at-dusk/releases/download/v19.0/Urithiru_V19_10_Renders.zip) | Cycles renders, 3,840 or 4,096 pixels on the long edge |
| [Film with music](https://github.com/tsubasawolfy/urithiru-at-dusk/releases/download/v19.0/Urithiru_V19_Scored.mp4) · [Silent film](https://github.com/tsubasawolfy/urithiru-at-dusk/releases/download/v19.0/Urithiru_V19.mp4) | 1920 × 1080, 24 fps, 20 seconds. The score is *Light in the Pass*, written for the original flight. |

Open the `.blend` in **Blender 5.2.1 LTS**. Leave automatic script execution off. Start in Solid mode, use **Numpad 0** for camera view and **Space** to follow the flight. Only the camera moves. The clouds are meshes with baked shading, so their silhouettes shift with the viewing angle.

For the stills, select a camera in `V19 | Photography · Dusk` and press **Ctrl + Numpad 0**. Its `resolution` property gives the intended dimensions. The flight camera retains the name `V14 | Flight`. To see just the city and its two adjoining ridges, hide `V19 | Ur Mountains and the cloud sea` in both the viewport and the render.

## Research and earlier work

- [Illustrated research notes](RESEARCH.md) explain the plan, cross section, eastern wings and stone colors. This V14 study covers the architecture and adjoining ridges. V19 adds the surrounding landscape.
- [V14 release](https://github.com/tsubasawolfy/urithiru-at-dusk/releases/tag/v14.0) includes the original editable scene and fourteen renders. [View the V14 project page](https://github.com/tsubasawolfy/urithiru-at-dusk/tree/v14.0).
- [Explore the V14 exterior on Sketchfab](https://sketchfab.com/3d-models/urithiru-at-dusk-the-stormlight-archive-f0d0ed201bf84d68aabf66c43edf72c3) or [build the lightweight GLB](scripts/README.md#build-the-lightweight-exterior).
- The [Python rendering tools](scripts/README.md) target the **V14** release scene. Run `python scripts/tower_study.py` to regenerate the dimensioned plan without Blender. GitHub’s source archives contain the repository files. The model and full-resolution artwork are separate release downloads.

## Credits and scope

Brandon Sanderson created the setting. Ben McSweeney’s architectural illustrations informed the reconstruction. The project creator interpreted the views, directed the design and reviewed the model. OpenAI tools assisted with concept exploration, Blender Python modeling, lighting, camera work, music, the gallery and documentation. All city images and film frames were rendered in Blender.

The sky uses [Qwantani Dusk 2 (Pure Sky)](https://polyhaven.com/a/qwantani_dusk_2_puresky) by Greg Zaal and Jarod Guest, courtesy of Poly Haven (CC0). The score uses samples from [Versilian Studios Chamber Orchestra 2, Community Edition](https://github.com/sgossner/VSCO-2-CE) (CC0).

This independent, non-commercial fan project has no official affiliation or endorsement. The setting belongs to its respective rights holders. Book scans and published illustrations are excluded. No commercial rights to the underlying works are granted. See [Dragonsteel’s fan art policy](https://www.brandonsanderson.com/pages/fan-art-policy).
