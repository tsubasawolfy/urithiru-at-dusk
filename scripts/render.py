"""Render PNGs from the V14 release file. See README.md for command lines."""

import argparse
from pathlib import Path
import sys

import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import cinematography as camera
import twilight


def options():
    p = argparse.ArgumentParser(description=__doc__)
    select = p.add_mutually_exclusive_group(required=True)
    select.add_argument("--list", action="store_true", help="Check the model and list the shots")
    select.add_argument("--views", nargs="+", help="Still numbers, e.g. 04 09, or all")
    select.add_argument("--frames", type=int, nargs=2, metavar=("START", "END"),
                        help="Inclusive frame range, 1 to 480")
    p.add_argument("--out", type=Path, default=Path("output"), help="PNG output directory")
    p.add_argument("--scale", type=int, default=100, help="Resolution percentage, 1 to 100")
    p.add_argument("--samples", type=int, help="Override the sample count")
    p.add_argument("--engine", choices=("cycles", "eevee"), help="Change the render engine")
    p.add_argument("--device", choices=("cpu", "gpu"), default="cpu",
                   help="Cycles device. GPU uses your existing Cycles preferences.")
    p.add_argument("--twilight", action="store_true", help="Apply the palette from twilight.py")
    p.add_argument("--rebuild-flight", action="store_true", help="Calculate and key the camera again")
    p.add_argument("--overwrite", action="store_true", help="Replace existing target PNG files")
    args = p.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if not 1 <= args.scale <= 100:
        p.error("Scale must be between 1 and 100")
    if args.samples is not None and not 1 <= args.samples <= 4096:
        p.error("Samples must be between 1 and 4096")
    if args.frames and not 1 <= args.frames[0] <= args.frames[1] <= camera.END:
        p.error(f"Choose an inclusive range between 1 and {camera.END}")
    if args.views:
        if args.views == ["all"]:
            args.views = list(camera.VIEWS)
        else:
            ids = {str(i): view for i, view in enumerate(camera.VIEWS, start=1)}
            if any(v.lstrip("0") not in ids for v in args.views):
                p.error("Use --views all or numbers between 01 and 14")
            args.views = list(dict.fromkeys(ids[v.lstrip("0")] for v in args.views))
    if args.rebuild_flight and args.views:
        p.error("The moving camera applies to --frames or --list")
    return args


def validate(scene):
    if camera.FLIGHT not in scene.objects:
        raise ValueError("Open the Urithiru V14 release .blend before running this script")
    for key in camera.VIEWS:
        ob, (width, height) = camera.get_view(scene, key)
        if ob.type != "CAMERA" or min(width, height) <= 0:
            raise ValueError(f"Invalid camera or image size for {key}")
    if scene.frame_start > 1 or scene.frame_end < camera.END:
        raise ValueError("The camera animation requires frames 1 through 480")


def configure(scene, args):
    output = scene.render
    output.resolution_percentage = args.scale
    output.image_settings.file_format = "PNG"
    output.image_settings.color_mode = "RGB"
    output.image_settings.color_depth = "8"
    output.use_file_extension = True
    output.use_compositing = True
    output.use_sequencer = False
    output.use_border = False
    output.use_stamp = False
    output.use_motion_blur = False
    output.use_persistent_data = True
    output.use_overwrite = args.overwrite
    output.use_placeholder = False
    engine = args.engine or ("eevee" if args.frames else "cycles")
    if engine == "eevee":
        twilight.eevee(scene, args.samples or 8)
        output.image_settings.compression = 10
    else:
        output.engine = "CYCLES"
        scene.cycles.device = args.device.upper()
        scene.cycles.samples = args.samples or 112
        scene.cycles.seed = 140
        scene.cycles.use_denoising = True
        scene.cycles.use_adaptive_sampling = True
        scene.cycles.adaptive_threshold = .015
        output.image_settings.compression = 30


def shoot(scene, subject, size, filename, animation=False):
    scene.camera = subject
    scene.render.resolution_x, scene.render.resolution_y = size
    scene.render.filepath = str(filename)
    scene.view_layers[0].update()
    print(f"{subject.name}  /  {scene.render.engine}  /  {filename}", flush=True)
    result = bpy.ops.render.render(animation=animation, write_still=not animation, scene=scene.name)
    if "FINISHED" not in result:
        raise RuntimeError(f"Render interrupted for {subject.name}")


def main():
    args = options()
    scene = bpy.context.scene
    validate(scene)
    if args.twilight:
        twilight.preset(scene)
    if args.rebuild_flight:
        camera.rebuild(scene)
    if args.list:
        for key in camera.VIEWS:
            _, (width, height) = camera.get_view(scene, key)
            print(f"{key:20} {width} x {height}")
        for start, end, _, label in camera.TAKES:
            print(f"Frames {start:03} to {end:03}   {label}")
        return

    folder = args.out.expanduser().resolve()
    folder.mkdir(parents=True, exist_ok=True)
    if args.frames:
        start, end = args.frames
        files = [folder / f"{n:04}.png" for n in range(start, end + 1)]
    else:
        files = [folder / (key + ".png") for key in args.views]
    if not args.overwrite:
        for path in files:
            if path.exists():
                raise FileExistsError(f"{path} exists. Use a new --out directory or --overwrite.")

    configure(scene, args)
    if args.frames:
        scene.frame_start, scene.frame_end, scene.frame_step = start, end, 1
        scene.use_preview_range = False
        scene.frame_set(start)
        shoot(scene, scene.objects[camera.FLIGHT], camera.SIZE, folder / "####", animation=True)
    else:
        scene.frame_set(1)
        for key, path in zip(args.views, files):
            shoot(scene, *camera.get_view(scene, key), path)
    for path in files:
        if not path.is_file() or path.stat().st_size == 0:
            raise RuntimeError(f"Missing output {path}")
    print(f"Wrote {len(files)} PNG file(s) to {folder}")


if __name__ == "__main__":
    main()
