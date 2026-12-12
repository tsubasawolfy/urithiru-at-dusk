"""Camera choreography for Urithiru. Distances are metres, focal lengths millimetres."""

from math import cos, pi, radians, sin, tan

from mathutils import Vector


FLIGHT = "V14 | Flight"
FPS = 24
SIZE = (1920, 1080)
VIEWS = (
    "01_east", "02_south", "03_west", "04_northwest", "05_southeast",
    "06_lastlight", "07_gardens", "08_portal", "09_bridges", "10_blue",
    "11_pilgrim", "12_market", "13_lanterns", "14_crown",
)


def ease(t, strength):
    """Slow down a little at the ends, keeping the camera in motion through cuts."""
    return t - strength * sin(2 * pi * t) / (2 * pi)


def summit(t):
    u = ease(t, 0.28)
    azimuth = radians(40 - 29 * u)
    radius = 2010 - 370 * u
    point = (-122 - radius * cos(azimuth), radius * sin(azimuth), 809 - 496 * u)
    return point, (-179 + 28 * u, 0, 322 + 60 * u), 33.45 - 2.9 * u


def terrace(t):
    u = ease(t, 0.19)
    azimuth = radians(29 - 24 * u)
    radius = 512 - 53 * u
    point = (-98 - radius * cos(azimuth), radius * sin(azimuth), 237 - 44 * u)
    return point, (-342 + 9 * u, 99 - 150 * u, 170 + 20 * u), 32


def avenue(t):
    """Descend between the markets, then look up towards the first bridge."""
    u = ease(t, 0.19)
    x = -568.5 + 121.5 * u
    y = -12.8 * (1 - u) ** 2.35
    z = 4.55 + 16.3 * (u - 0.665) ** 2
    pitch = radians(13.35 + 2.65 * cos(1.52 * pi * u) + 5.9 * u**4)
    yaw = radians(8.35 * (1 - u) ** 1.67)
    look = (x + 84 * cos(yaw), y + 84 * sin(yaw), z + 84 * tan(pitch))
    return (x, y, z), look, 19.2


def window(t):
    u = ease(t, 0.25)
    point = (310 + 514 * u, -12 + 22 * u, 174 + 352 * u)
    return point, (14, 0, 550 + 53 * u), 19.8 + 6 * u


# Inclusive frame ranges. The last frame of each take holds until the next cut.
TAKES = (
    (1, 108, summit, "Above the Oathgates"),
    (109, 198, terrace, "Terrace gardens"),
    (199, 378, avenue, "Through the west gate"),
    (379, 480, window, "Light in the pass"),
)
END = TAKES[-1][1]


def get_view(scene, key):
    camera = scene.objects["V14 | " + key]
    width, height = camera["resolution"]
    return camera, (width, height)


def rebuild(scene):
    """Regenerate only the moving camera's animation in the loaded scene."""
    camera = scene.objects[FLIGHT]
    camera.animation_data_clear()
    camera.data.animation_data_clear()
    camera.rotation_mode = "QUATERNION"
    camera.data.type = "PERSP"
    camera.data.sensor_fit = "HORIZONTAL"
    camera.data.sensor_width = 36
    camera.data.clip_start = 0.16
    camera.data.clip_end = 15000
    camera.data.dof.use_dof = False

    for start, stop, path, _ in TAKES:
        previous = None
        for frame in range(start, stop + 1):
            position, target, lens = path((frame - start) / (stop - start))
            rotation = (Vector(target) - Vector(position)).to_track_quat("-Z", "Y")
            if previous is not None:
                rotation.make_compatible(previous)
            previous = rotation.copy()
            camera.location = position
            camera.rotation_quaternion = rotation
            camera.data.lens = lens
            camera.keyframe_insert("location", frame=frame)
            camera.keyframe_insert("rotation_quaternion", frame=frame)
            camera.data.keyframe_insert("lens", frame=frame)

    cuts = {end for _, end, _, _ in TAKES}
    for owner in (camera, camera.data):
        animation = owner.animation_data
        for layer in animation.action.layers:
            for strip in layer.strips:
                channels = strip.channelbag(animation.action_slot)
                for curve in channels.fcurves:
                    for key in curve.keyframe_points:
                        key.interpolation = "CONSTANT" if round(key.co.x) in cuts else "LINEAR"
                    curve.update()

    scene.frame_start = 1
    scene.frame_end = END
    scene.frame_step = 1
    scene.render.fps = FPS
    scene.render.fps_base = 1
    scene.render.use_motion_blur = False
    scene.render.resolution_x, scene.render.resolution_y = SIZE
    scene.camera = camera
    scene.frame_set(1)
