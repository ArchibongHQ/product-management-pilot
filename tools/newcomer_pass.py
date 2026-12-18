#!/usr/bin/env python3
"""Plan and score a newcomer pass over ordered screenshots.

A newcomer sees one screen per turn. First they predict what the
screen does and what happens next. Then the next screen reveals the
answer. Closing questions check what they understood overall.

Subcommands:
  plan   write a session plan JSON from ordered screenshot paths
  score  score an answers JSON file against a plan
  tile   tile screenshots into one image when Pillow is present

No image library is required. Tiling degrades plainly without one.
Exit codes: 0 ok, 1 bad input, 2 bad usage.
"""
import argparse
import json
import sys
from pathlib import Path

DEFAULT_PROMPTS = [
    "What do you think this screen is for?",
    "What would you tap or click first, and why?",
    "What do you expect to happen next?",
]
CLOSING = [
    "In one sentence, what does this product do?",
    "Who is it for?",
    "What was the most confusing moment?",
]


def build_plan(screens, prompts=None):
    prompts = prompts or DEFAULT_PROMPTS
    turns = []
    for index, screen in enumerate(screens):
        turns.append({
            "turn": index + 1,
            "screen": screen,
            "predict": prompts,
            "reveal": ("Show the next screen only after the prediction "
                       "is recorded." if index + 1 < len(screens)
                       else "Last screen. Ask the closing questions."),
        })
    return {"screens": list(screens), "turns": turns, "closing": CLOSING}


def score_answers(plan, answers):
    """Answers: list of {screen, prediction, correct} or {score} items."""
    items = answers.get("answers", answers) if isinstance(answers, dict) else answers
    if not isinstance(items, list):
        return None
    total = len(plan.get("screens", []))
    scored = []
    points = 0.0
    for item in items:
        if not isinstance(item, dict):
            continue
        if "score" in item:
            value = float(item["score"])
        else:
            value = 1.0 if item.get("correct") else 0.0
        points += value
        scored.append({"screen": item.get("screen", ""),
                       "prediction": item.get("prediction", ""),
                       "points": value})
    closing = answers.get("closing", {}) if isinstance(answers, dict) else {}
    return {
        "screens_in_plan": total,
        "answers_scored": len(scored),
        "points": points,
        "max_points": len(scored),
        "percent": round(100.0 * points / len(scored), 1) if scored else 0.0,
        "closing_answered": len(closing) if isinstance(closing, dict) else 0,
        "detail": scored,
    }


def tile(screens, out, columns=3):
    try:
        from PIL import Image
    except ImportError:
        print("Pillow is not installed, so tiling is skipped. "
              "The plan and score steps do not need it.")
        return 0
    images = [Image.open(screen) for screen in screens]
    if not images:
        print("ERROR no screens to tile")
        return 1
    width = max(image.width for image in images)
    height = max(image.height for image in images)
    rows = (len(images) + columns - 1) // columns
    sheet = Image.new("RGB", (width * columns, height * rows), "white")
    for index, image in enumerate(images):
        sheet.paste(image, ((index % columns) * width, (index // columns) * height))
    sheet.save(out)
    print("Tiled %d screen(s) into %s" % (len(images), out))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    plan_p = sub.add_parser("plan", help="write a session plan JSON")
    plan_p.add_argument("--screens", nargs="+", required=True,
                        help="screenshot paths, in order")
    plan_p.add_argument("--prompts",
                        help="JSON list or text file, one prompt per line")
    plan_p.add_argument("--out", required=True, help="plan JSON to write")
    score_p = sub.add_parser("score", help="score an answers file")
    score_p.add_argument("--plan", required=True)
    score_p.add_argument("--answers", required=True)
    score_p.add_argument("--out", help="optional score JSON to write")
    tile_p = sub.add_parser("tile", help="tile screenshots, if Pillow exists")
    tile_p.add_argument("--screens", nargs="+", required=True)
    tile_p.add_argument("--out", required=True)
    tile_p.add_argument("--columns", type=int, default=3)
    args = parser.parse_args(argv)
    if args.command == "plan":
        missing = [s for s in args.screens if not Path(s).is_file()]
        if missing:
            print("ERROR screenshot does not exist: %s" % missing[0])
            return 1
        prompts = None
        if args.prompts:
            raw = Path(args.prompts).read_text(encoding="utf-8")
            try:
                prompts = json.loads(raw)
            except ValueError:
                prompts = [line.strip() for line in raw.splitlines() if line.strip()]
        plan = build_plan(args.screens, prompts)
        Path(args.out).write_text(json.dumps(plan, indent=2) + "\n", encoding="utf-8")
        print("Plan written to %s: %d turn(s), one screen per turn"
              % (args.out, len(plan["turns"])))
        return 0
    if args.command == "score":
        try:
            plan = json.loads(Path(args.plan).read_text(encoding="utf-8"))
            answers = json.loads(Path(args.answers).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            print("ERROR cannot read plan or answers: %s" % exc)
            return 1
        result = score_answers(plan, answers)
        if result is None:
            print("ERROR answers must be a list, or an object with an answers list")
            return 1
        print("Score: %s of %s points (%.1f percent), %d closing answer(s)"
              % (result["points"], result["max_points"], result["percent"],
                 result["closing_answered"]))
        if args.out:
            Path(args.out).write_text(json.dumps(result, indent=2) + "\n",
                                      encoding="utf-8")
        return 0
    return tile(args.screens, args.out, args.columns)


if __name__ == "__main__":
    sys.exit(main())
