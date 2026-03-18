from __future__ import annotations

import argparse
import re
import textwrap
from pathlib import Path


SCENE_LIBRARY = (
    (
        ("burnout", "exhaustion", "fatigue", "overload", "tired"),
        "late-night office reset",
        "A moody late-night office scene with glowing monitors, a half-finished notebook, and the author visibly worn down but still in command of the room.",
    ),
    (
        ("leadership", "team", "manager", "culture", "people"),
        "executive team huddle",
        "A sharp editorial scene with the author leading a small team huddle in a glass-walled meeting room, diagrams and decisions visible in the background.",
    ),
    (
        ("architecture", "system", "platform", "infrastructure", "technical"),
        "systems war room",
        "A high-focus systems war room with whiteboards, architecture sketches, and operational dashboards framing the author as the strategic lead.",
    ),
    (
        ("customer", "business", "revenue", "executive", "board"),
        "boardroom decision moment",
        "A clean, modern boardroom scene with customer metrics on a large screen while the author drives a hard decision with calm authority.",
    ),
    (
        ("security", "risk", "breach", "threat", "compliance"),
        "security operations floor",
        "A cinematic security-operations environment with live dashboards and subtle urgency, positioning the author in the center of incident-level decision making.",
    ),
)


def infer_scene(context: str) -> tuple[str, str]:
    lowered = context.lower()
    for keywords, scene_name, scene_description in SCENE_LIBRARY:
        if any(keyword in lowered for keyword in keywords):
            return scene_name, scene_description
    return (
        "editorial workspace portrait",
        "A polished editorial workspace scene that feels specific to the article rather than generic, with meaningful props and a strong sense of point of view.",
    )


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "substack-hero"


def build_prompt_package(title: str, summary: str, headshot_reference: str, situation: str | None) -> str:
    scene_name, scene_description = infer_scene(f"{title} {summary} {situation or ''}")
    active_situation = situation or scene_name
    suggested_filename = f"{slugify(title)}-hero.png"

    prompt = textwrap.dedent(
        f"""
        Use the attached reference image {headshot_reference} to preserve the author's identity, facial features, and general age.
        Create a realistic editorial hero image for a Substack article titled \"{title}\".
        Scene: {active_situation}. {scene_description}
        Article context: {summary}
        Composition: cinematic 16:9 frame, medium-to-wide shot, strong subject separation, authentic environment, no floating UI.
        Styling: modern editorial photography, natural skin texture, grounded wardrobe, realistic lighting, subtle depth of field.
        Required details: make the setting, props, and body language reflect the article's core argument; keep the mood specific and believable.
        Avoid: text overlays, watermarks, extra limbs, distorted hands, duplicate people, plastic skin, generic stock-photo smiles, or cartoon styling.
        """
    ).strip()

    alt_text = (
        f"Editorial hero image for '{title}' showing the author in the {active_situation} scene that reflects the article's theme."
    )

    return textwrap.dedent(
        f"""
        Nano Banana Image Package
        =========================

        Title: {title}
        Suggested Scene: {active_situation}
        Reference Image: {headshot_reference}
        Suggested Output Filename: {suggested_filename}

        Scene Brief
        -----------
        {scene_description}

        Prompt
        ------
        {prompt}

        Alt Text
        --------
        {alt_text}
        """
    ).strip()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build a Nano Banana-ready hero image prompt package for a Substack article.",
    )
    parser.add_argument("--title", required=True, help="Article title.")
    parser.add_argument(
        "--summary",
        required=True,
        help="Short summary of the article angle or argument.",
    )
    parser.add_argument(
        "--headshot",
        default="[HEADSHOT_IMAGE]",
        help="Reference image filename or placeholder for the author's headshot.",
    )
    parser.add_argument(
        "--situation",
        help="Optional explicit scene override, such as 'airport gate strategy session' or 'late-night architecture review'.",
    )
    parser.add_argument(
        "--output",
        help="Optional path for saving the generated prompt package. Prints to stdout when omitted.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    package = build_prompt_package(args.title, args.summary, args.headshot, args.situation)

    if args.output:
        output_path = Path(args.output)
        output_path.write_text(package + "\n", encoding="utf-8")
        print(f"Wrote prompt package to {output_path}")
        return

    print(package)


if __name__ == "__main__":
    main()
