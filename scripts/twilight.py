"""Edit the light rig and the two sky gradients in the released scene.

All values are absolute. Reapplying this preset leaves light intensities unchanged.
The version prefixes in the model's object names are internal Blender identifiers.
"""

import bpy
from mathutils import Vector


# Name, position, strength, linear RGB, apparent diameter in radians.
SUNS = (
    ("Warm southwest sun", (-1490, -2210, 1010), 4.35, (1, .476, .213), .072),
    ("Warm east key", (2160, -445, 832), 1.63, (1, .502, .253), .098),
    ("Soft north sky", (-750, 1820, 2420), .43, (.335, .534, 1), .38),
    ("North edge", (1180, 1900, 1180), 1.43, (.314, .595, 1), .098),
)

SKY = {
    "Indigo to the last daylight": (
        (0, (.002, .005, .018)),
        (.15, (.006, .019, .052)),
        (.33, (.023, .082, .145)),
        (.48, (.097, .183, .302)),
        (.60, (.054, .187, .357)),
        (.795, (.009, .065, .16)),
        (.935, (.004, .013, .056)),
        (1, (.0009, .003, .017)),
    ),
    "Apricot horizon": (
        (0, (3.6, 1.57, .38)),
        (.24, (.683, .187, .034)),
        (.57, (.133, .025, .017)),
        (.85, (.019, .004, .014)),
        (1, (0, 0, 0)),
    ),
}

# Match the ends of Blender material names, independent of collection order.
EMISSIONS = {
    "Lamplit | Amber": 3.6,
    "Lamplit | Honey": 9.5,
    "Lamplit | Opal": 1.8,
    "Outer bay | Blue schist glass": .30,
    "Cove | Aquamarine": 3.1,
    "Market | Light": 12.,
    "Market | Amber": 8.,
    "Sky reflection in the slot": .655,
    "West | Amber lamps": 11.5,
    "West | Stormlight opal": 9.,
    "West | Cut blue crystal": .38,
    "Pale blue gemstones": 4.2,
}


def preset(scene):
    """Apply the dusk palette to the existing world, lights and compositor."""
    lamps = {o.name.split(" | ", 1)[-1]: o for o in scene.objects if o.type == "LIGHT"}
    for name, xyz, strength, color, angle in SUNS:
        ob = lamps[name]
        ob.location = xyz
        ob.rotation_euler = (Vector((0, 0, 240)) - ob.location).to_track_quat("-Z", "Y").to_euler()
        ob.data.energy = strength
        ob.data.color = color
        ob.data.angle = angle

    lamps["Cool open-sky fill"].data.energy = 270000
    lamps["Soft eastern rim"].data.energy = 640000
    lamps["West | Warm vestibule"].data.energy = 2675.2
    for name, ob in lamps.items():
        if name.startswith("West | Avenue clerestory"):
            index = int(name[-2:])
            ob.data.energy = 5068 if index < 2 else 7280
            if index % 2 == 0:
                ob.data.color = (.18, .62, 1)
        elif name.startswith("West | Bridge wash"):
            ob.data.energy = 1206 if name.endswith("00") else 1404
            ob.data.color = (.266, .594, 1.)
        elif name.startswith("West | Avenue amber"):
            ob.data.energy = 341.25
        elif name.startswith("West | Threshold lumen"):
            ob.data.energy = 318.5

    materials = {m.name.split(" | ", 1)[-1]: m for m in bpy.data.materials}
    for name, power in EMISSIONS.items():
        shader = materials[name].node_tree.nodes["Principled BSDF"]
        shader.inputs["Emission Strength"].default_value = power
        if name == "Sky reflection in the slot":
            glass = shader.inputs["Emission Color"].links[0].from_node.color_ramp
            glass.elements[0].color = (.006, .198, .46, 1)
            glass.elements[1].color = (.182, .71, 1., 1)

    nodes = {node.label: node for node in scene.world.node_tree.nodes}
    for label, stops in SKY.items():
        gradient = nodes[label].color_ramp
        gradient.interpolation = "B_SPLINE"
        for element, (position, color) in zip(gradient.elements, stops, strict=True):
            element.position = position
            element.color = (*color, 1)

    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.view_settings.exposure = 0.24
    scene.render.use_compositing = True
    glow = scene.compositing_node_group.nodes["Glare"]
    for name, value in {
        "Type": "Bloom", "Quality": "High", "Threshold": 1.18,
        "Smoothness": .44, "Strength": .265, "Size": .53, "Saturation": .96,
    }.items():
        glow.inputs[name].default_value = value


def eevee(scene, samples=8):
    """Use the lighting budget of the four moving shots."""
    scene.render.engine = "BLENDER_EEVEE"
    settings = scene.eevee
    settings.shadow_pool_size = "1024"
    settings.taa_render_samples = samples
    settings.shadow_ray_count = 1
    settings.shadow_step_count = 4
    settings.use_raytracing = False
    settings.use_fast_gi = False
    settings.shadow_resolution_scale = .8
    # Reserve shadow tiles for sunlight and fixtures close to the camera path.
    for ob in scene.objects:
        if ob.type == "LIGHT" and not ob.hide_render and ob.data.type != "SUN":
            ob.data.use_shadow = "vestibule" in ob.name or "Avenue clerestory" in ob.name
    scene.compositing_node_group.nodes["Glare"].inputs["Quality"].default_value = "Medium"
