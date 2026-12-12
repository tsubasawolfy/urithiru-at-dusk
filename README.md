# Urithiru at dusk

An unofficial architectural study of the tower city in Brandon Sanderson’s *The Stormlight Archive*. This fan project depicts locations through *Rhythm of War*. The reference links may contain further spoilers.

![The tower above the Oathgate plaza, with light catching the western terraces](previews/06_lastlight.jpg)

Why does Urithiru look almost round from above, yet so narrow when seen between the mountains? This Blender model gives the ten tiers different centres. Follow the western terraces around the tower and the curve gives way to two rounded wings framing a blue window.

## Explore the city

[Explore the tower in 3D on Sketchfab](https://sketchfab.com/3d-models/urithiru-at-dusk-the-stormlight-archive-f0d0ed201bf84d68aabf66c43edf72c3). Start above the ten Oathgates, then turn the model around to see the blue window between the ridges. This lightweight version shows the exterior.

[Download the full scene or the renders from the V14 release](https://github.com/tsubasawolfy/urithiru-at-dusk/releases/tag/v14.0). The **Source code** archives contain the documentation, small previews and scripts.

| Download | Inside |
| --- | --- |
| `Urithiru_V14.blend` | The full editable Blender scene with materials, two ridges, ten Oathgates, terrace gardens, the Grand Avenue and a 20-second camera flight |
| `Urithiru_V14_14_Renders.zip` | Fourteen full-resolution Cycles renders. Each PNG has a long edge of 3,840 or 4,032 pixels. |

Open the model in **Blender 5.2.1 LTS**. The file contains all its scene assets. Leave automatic script execution off. Use **Numpad 0** for the active camera and **Space** for playback. In a heavy scene, use Solid shading to follow the path, then switch to Rendered for the light and materials.

| From the plaza | Inside the tower |
| --- | --- |
| ![Oathgates and ten tiers from the northwest](previews/04_northwest.jpg) | ![The west gate and the approach to the avenue](previews/08_portal.jpg) |
| **04 · Northwest.** Ten circular platforms give a sense of the tower’s footprint. | **08 · West gate.** Look for the figures beneath the arch. |
| ![Farm plots and pavilions](previews/07_gardens.jpg) | ![Straight bridges crossing the Grand Avenue](previews/09_bridges.jpg) |
| **07 · Gardens.** The paths follow the curve of the terraces. | **09 · Grand Avenue.** Flat bridges cross the daylight from the skylights. |

The flight begins above the plaza, skims the gardens, passes under the west gate and finally rises along the eastern glass. Select the camera `V14 | Flight` to return to it. The scene contains keyframes for the camera only. No film or soundtrack is bundled.

## From page to model

[Read the illustrated research notes](RESEARCH.md) for the reasoning behind the offset tiers, tower height, eastern wings, stone colours and bridges. The notes separate published descriptions from choices made for this model.

[Render a still or a sequence](scripts/README.md) with the Blender Python tools. They use the release scene for the architecture. To inspect the basic dimensions without Blender, run `python scripts/tower_study.py` in the repository root.

[Build the interactive exterior](scripts/README.md#build-the-lightweight-exterior) as a standalone GLB for a browser or a 3D viewer. The smaller mesh keeps the two ridges, the window and the Oathgate platforms. Use the full .blend to explore the rooms or follow the camera indoors.

## Credits and scope

The world and setting belong to Brandon Sanderson and their respective rights holders. Ben McSweeney’s architectural illustrations informed the spatial reading. The project creator interpreted the views, directed the design and reviewed the geometry. OpenAI tools assisted with concept exploration, Blender Python modelling, lighting, camera work and documentation. The images here are renders of the 3D scene.

This is a non-commercial fan interpretation with no official affiliation or endorsement. The published illustrations and book scans are excluded. The project grants no commercial rights to the underlying works. See [Dragonsteel’s fan art policy](https://www.brandonsanderson.com/pages/fan-art-policy).
