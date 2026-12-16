import os
import subprocess
import textwrap
from PIL import Image, ImageDraw, ImageFont, ImageSequence

FFMPEG = r"C:\Users\deepa\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v9.0.2.exe"
REPO_IMG = r"C:\Users\deepa\Desktop\ansys-hfss-models\images"
ASSETS = r"C:\Users\deepa\.gemini\antigravity\brain\7fc2812f-638e-41b9-84c0-4de790d4e297\scratch\video_assets"

W, H = 1280, 720
FPS = 24
DURATION = 40
TOTAL_FRAMES = FPS * DURATION  # 960 frames = exact 40.0s

FONT_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_REG = r"C:\Windows\Fonts\segoeui.ttf"
if not os.path.exists(FONT_REG):
    FONT_REG = r"C:\Windows\Fonts\arial.ttf"
    FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"

font_title = ImageFont.truetype(FONT_BOLD, 20)
font_sub = ImageFont.truetype(FONT_REG, 22)


def fit_to_canvas(img: Image.Image) -> Image.Image:
    """Letterbox image cleanly on a clean white/light-slate 1280x720 frame with bottom room for subtitles."""
    canvas = Image.new("RGB", (W, H), (248, 250, 252))
    top_pad, bottom_pad, side_pad = 48, 92, 24
    avail_w = W - 2 * side_pad
    avail_h = H - top_pad - bottom_pad
    src = img.convert("RGB")
    scale = min(avail_w / src.width, avail_h / src.height)
    nw, nh = int(src.width * scale), int(src.height * scale)
    resized = src.resize((nw, nh), Image.Resampling.LANCZOS)
    x = (W - nw) // 2
    y = top_pad + (avail_h - nh) // 2
    canvas.paste(resized, (x, y))
    return canvas


def draw_overlays(frame: Image.Image, header: str, subtitle: str) -> Image.Image:
    """Draw a minimal top header bar and clean bottom subtitle pill."""
    overlay = frame.convert("RGBA")
    draw = ImageDraw.Draw(overlay)

    # Top header bar
    draw.rectangle([(0, 0), (W, 42)], fill=(15, 23, 42, 220))
    draw.text((20, 9), header, font=font_title, fill=(241, 245, 249, 255))

    # Minimal subtitle pill at bottom
    if subtitle:
        lines = textwrap.wrap(subtitle, width=78)
        line_h = 28
        box_h = len(lines) * line_h + 18
        max_tw = max(draw.textlength(ln, font=font_sub) for ln in lines)
        box_w = int(min(W - 60, max_tw + 44))
        bx0 = (W - box_w) // 2
        by1 = H - 16
        by0 = by1 - box_h
        draw.rounded_rectangle([(bx0, by0), (bx0 + box_w, by1)], radius=12, fill=(15, 23, 42, 225))
        for idx, ln in enumerate(lines):
            tw = draw.textlength(ln, font=font_sub)
            tx = (W - tw) // 2
            ty = by0 + 9 + idx * line_h
            draw.text((tx, ty), ln, font=font_sub, fill=(255, 255, 255, 255))

    return overlay.convert("RGB")


def render_video(out_path: str, header: str, segments):
    """Stream 960 RGB frames (40.0s @ 24fps) directly into ffmpeg H.264."""
    cmd = [
        FFMPEG, "-y",
        "-f", "rawvideo",
        "-vcodec", "rawvideo",
        "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}",
        "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        out_path,
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    # Pre-fit static/animation frames once for fast rendering
    cache = {}
    for seg in segments:
        frames_list = seg["frames"]
        key = id(frames_list)
        if key not in cache:
            cache[key] = [fit_to_canvas(im) for im in frames_list]

    for fidx in range(TOTAL_FRAMES):
        t = fidx / FPS
        active_seg = segments[-1]
        for seg in segments:
            if seg["start"] <= t < seg["end"]:
                active_seg = seg
                break

        fitted_list = cache[id(active_seg["frames"])]
        if len(fitted_list) == 1:
            base = fitted_list[0]
        else:
            # Advance animation frame at ~12 fps
            anim_idx = int((t - active_seg["start"]) * 12) % len(fitted_list)
            base = fitted_list[anim_idx]

        # Subtle 0.35s cross-fade at segment boundaries
        dt_start = t - active_seg["start"]
        if dt_start < 0.35 and active_seg["prev_frames"] is not None:
            prev_list = cache[id(active_seg["prev_frames"])]
            prev_base = prev_list[-1] if len(prev_list) > 1 else prev_list[0]
            alpha = dt_start / 0.35
            base = Image.blend(prev_base, base, alpha)

        sub = ""
        for s_t0, s_t1, s_txt in active_seg["subs"]:
            if s_t0 <= t < s_t1:
                sub = s_txt
                break

        final_frame = draw_overlays(base, header, sub)
        proc.stdin.write(final_frame.tobytes())

    proc.stdin.close()
    _, err = proc.communicate()
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {err.decode(errors='ignore')}")
    print(f"Rendered {out_path} ({os.path.getsize(out_path)} bytes)", flush=True)


def main():
    # --- Video 1: Part A WR-90 E-Plane Tee (10 GHz) ---
    tee_geom = [Image.open(os.path.join(ASSETS, "e_plane_tee_geom.png"))]
    tee_anim = [
        Image.open(os.path.join(ASSETS, "part_a_frames", f"frame_{i:02d}.png"))
        for i in range(18)
    ]
    tee_sparam = [Image.open(os.path.join(REPO_IMG, "e_plane_tee_s_params.png"))]
    tee_phase = [Image.open(os.path.join(REPO_IMG, "e_plane_tee_phase_split.png"))]

    part_a_segments = [
        {
            "start": 0.0, "end": 6.0, "frames": tee_geom, "prev_frames": None,
            "subs": [(0.0, 6.0, "A 3-port WR-90 waveguide E-plane Tee for 10 GHz X-band operation (22.86 x 10.16 mm, fc = 6.56 GHz).")],
        },
        {
            "start": 6.0, "end": 18.0, "frames": tee_anim, "prev_frames": tee_geom,
            "subs": [
                (6.0, 12.0, "Exciting Port 3 (E-plane arm) launches a TE10 wave that splits equally into collinear Ports 1 and 2."),
                (12.0, 18.0, "Because the branch aligns with the E-field, Ports 1 and 2 receive equal power 180 deg out of phase."),
            ],
        },
        {
            "start": 18.0, "end": 29.0, "frames": tee_sparam, "prev_frames": tee_anim,
            "subs": [
                (18.0, 23.5, "Simulated S-parameters (8-12 GHz): clean single-mode TE10 propagation across the full X-band."),
                (23.5, 29.0, "At 10 GHz: S11 = -11.40 dB, S22 = -11.47 dB, S21 = -2.71 dB, S31 = -4.07 dB, S33 = -6.65 dB."),
            ],
        },
        {
            "start": 29.0, "end": 36.0, "frames": tee_phase, "prev_frames": tee_sparam,
            "subs": [(29.0, 36.0, "Phase response confirms S13 and S23 maintain a ~180 deg phase reversal across 8-12 GHz.")],
        },
        {
            "start": 36.0, "end": 40.0, "frames": tee_anim, "prev_frames": tee_phase,
            "subs": [(36.0, 40.0, "Simulated in Ansys HFSS Student 2025 R2 — verified X-band E-plane power divider.")],
        },
    ]

    render_video(
        r"C:\Users\deepa\Desktop\Part_A_WR90_E_Plane_Tee_10GHz.mp4",
        "Part A  |  X-Band WR-90 E-Plane Tee Junction (10 GHz)",
        part_a_segments,
    )

    # --- Video 2: Part B 4-Element 2.4 GHz Patch Array + Beam-Scanning ---
    arr_model = [Image.open(os.path.join(REPO_IMG, "patch_array_3d_model.png"))]
    gif_img = Image.open(os.path.join(REPO_IMG, "patch_antenna_wave_animation.gif"))
    patch_anim = [fr.copy().convert("RGB") for fr in ImageSequence.Iterator(gif_img)]
    arr_sparam = [Image.open(os.path.join(REPO_IMG, "patch_array_s_params.png"))]
    pat_0 = [Image.open(os.path.join(REPO_IMG, "patch_array_pattern_0deg.png"))]
    pat_45 = [Image.open(os.path.join(REPO_IMG, "patch_array_pattern_45deg.png"))]
    pat_90 = [Image.open(os.path.join(REPO_IMG, "patch_array_pattern_90deg.png"))]
    gain_0 = [Image.open(os.path.join(REPO_IMG, "patch_array_3d_gain_0deg.png"))]
    gain_90 = [Image.open(os.path.join(REPO_IMG, "patch_array_3d_gain_90deg.png"))]

    part_b_segments = [
        {
            "start": 0.0, "end": 6.0, "frames": arr_model, "prev_frames": None,
            "subs": [(0.0, 6.0, "A 2.4 GHz 4-element linear microstrip patch array on 1.6 mm FR4 (spacing d = 62.5 mm = 0.5 lambda0).")],
        },
        {
            "start": 6.0, "end": 14.0, "frames": patch_anim, "prev_frames": arr_model,
            "subs": [(6.0, 14.0, "Inset-fed 50-ohm patches excite the TM10 mode, showing E-field waves traveling to both radiating edges.")],
        },
        {
            "start": 14.0, "end": 20.0, "frames": arr_sparam, "prev_frames": patch_anim,
            "subs": [(14.0, 20.0, "Return loss reaches S11 = -24.7 dB and S22 = -33.9 dB near 2.34 GHz, with low coupling (S21 < -22.7 dB).")],
        },
        {
            "start": 20.0, "end": 24.5, "frames": pat_0, "prev_frames": arr_sparam,
            "subs": [(20.0, 24.5, "Broadside (delta-phi = 0 deg): all 4 ports in phase focus the main beam at theta = 0 deg.")],
        },
        {
            "start": 24.5, "end": 28.8, "frames": pat_45, "prev_frames": pat_0,
            "subs": [(24.5, 28.8, "Progressive phase shift delta-phi = 45 deg (0, 45, 90, 135 deg) steers the beam to ~14.5 deg.")],
        },
        {
            "start": 28.8, "end": 33.0, "frames": pat_90, "prev_frames": pat_45,
            "subs": [(28.8, 33.0, "Increasing delta-phi to 90 deg (0, 90, 180, 270 deg) tilts the main lobe further to ~30 deg.")],
        },
        {
            "start": 33.0, "end": 36.5, "frames": gain_0, "prev_frames": pat_90,
            "subs": [(33.0, 36.5, "3D Polar Gain at 2.4 GHz confirms a directive broadside beam at delta-phi = 0 deg.")],
        },
        {
            "start": 36.5, "end": 40.0, "frames": gain_90, "prev_frames": gain_0,
            "subs": [(36.5, 40.0, "3D Polar Gain at delta-phi = 90 deg — electronic beam-scanning verified in Ansys HFSS Student 2025 R2.")],
        },
    ]

    render_video(
        r"C:\Users\deepa\Desktop\Part_B_4Elem_Patch_Array_BeamScan.mp4",
        "Part B  |  2.4 GHz 4-Element Patch Array & Beam-Scanning",
        part_b_segments,
    )


if __name__ == "__main__":
    main()
