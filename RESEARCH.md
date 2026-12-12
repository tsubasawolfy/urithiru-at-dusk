# Reading Urithiru in three dimensions

[Back to the model](README.md) · Architectural details through *Rhythm of War*. External references can contain later spoilers.

The most useful test for a proposed shape was whether it explained the plan, the south section and the east view at the same time. The choices below describe one reconstruction. All dimensions in the drawing come from the model.

![Plan of ten offset arcs beside a stepped elevation. The two east wings overlap in the elevation and stop at the eighth tier.](previews/layout.svg)

## Why the crown is almost round

Ben McSweeney’s [views of Urithiru in Shallan’s sketchbook](https://coppermind.net/wiki/File%3AUrithiru.jpg), published in *Oathbringer*, show a curved western frontage and a much straighter eastern face. In the plan, the top reads as considerably more than a half-circle. The project uses a different centre for each tier while keeping the same east cut at **X = 0**. In Blender, +X is east, +Y is north and +Z is up.

The crown has a model radius of 60 m. Moving its centre 48.54 m west of the cut preserves an arc of **288°**, or four fifths of the circumference. The fraction describes the arc length. The drawing does not specify an exact angle. The lower tiers step back at different rates, leaving room for five projecting supports on either side.

![Top of the tower and the curved roofline](previews/14_crown.jpg)

The labelled plan and elevation can be regenerated with [tower_study.py](scripts/tower_study.py). It prints all ten radii, offsets and roof levels. The diagram uses different scales for the two views and leaves out trim and terrain so the cut is visible.

## How tall is the city?

Illustrator Ben McSweeney gave approximate floor counts and heights in a [2020 discussion, quoted on 17th Shard](https://www.17thshard.com/forums/topic/95182-urithirus-size/). Taking 18 floors per tier and a floor pitch of 15 feet gives the following working grid.

| Model dimension | Calculation | Result |
| --- | --- | ---: |
| Floor pitch | 15 × 0.3048 m | 4.572 m |
| One tier | 18 × 4.572 m | 82.296 m |
| Ten tiers | 180 × 4.572 m | 822.96 m |

A floor pitch includes structure between rooms. The total measures the nominal stack above the plaza datum. The decimal places keep the meshes aligned and do not indicate survey precision. Estimates based on the drawings vary, as the [reader discussion of tower dimensions](https://www.17thshard.com/forums/topic/61009-ob-dimensions-of-urithiru/) illustrates.

## Why the east has two wings

| The pass from the east | Looking up the window |
| --- | --- |
| ![Two ridges framing the east elevation](previews/01_east.jpg) | <img src="previews/10_blue.jpg" alt="Blue window at the centre of the pass" width="235"> |

The side projection shows a raised mass against the tower. The plan suggests a pair of curved ends, and the east view leaves a strip of glass in the middle. Mirroring a D-shaped footprint across the centreline makes the two wings overlap in the side projection. From the east, the ridges conceal more of each wing toward the base. The model stops both wings at the eighth roof, about 658 m above the datum. Each spans 52 m across the north–south axis, with a 70 m gap. Their dimensions, window tracery and internal function remain interpretive.

## What connects the plaza to the glass?

The ten discs are based on the [Oathgate plan in Shallan’s sketchbook](https://coppermind.net/wiki/File%3AUrithiru_topdown_view.jpg). The platform approach and central control building are described in Brandon Sanderson’s [*Oathbringer*, chapters 22–24](https://reactormag.com/oathbringer-by-brandon-sanderson-chapters-22-24/). The domed roofs, paving patterns, market and exact spacing are design choices.

![Market and small figures on the plaza](previews/12_market.jpg)

The west gate leads into a long avenue. The [atrium sketch from *Rhythm of War*](https://coppermind.net/wiki/File%3AShallan%27s_Sketchbook_-_The_Atrium.jpg) and the lift descriptions in [*Oathbringer*, chapters 4–6](https://reactormag.com/oathbringer-by-brandon-sanderson-chapters-4-6/), informed the tall eastern opening. The model places 24 level bridges over the avenue and three more in the atrium. Their number, equal-depth decks and railings are modelling decisions. A separate fan-made Blender study of the Grand Avenue was consulted for bridge proportions. Its scene and meshes are excluded.

## Stone and inhabited terraces

*Oathbringer*, [chapters 7–9](https://reactormag.com/oathbringer-by-brandon-sanderson-chapters-7-9/), describes coloured bands within the stone. Those passages concern interiors. For this model, subdued stone, cool eastern glass and pockets of amber light make the inhabited levels visible at dusk. The crop rows and small figures supply scale. The two adjoining ridges show how the building sits against the mountain. The wider range, clouds and regional geography are outside this study.
