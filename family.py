"""Interpret local camera capabilities without guessing from a product name."""
import re


# Product names vary between ONVIF and packaging. No model alone enables
# a physical action. Each setting needs a recognised response on this unit.
def profile(model, firmware):
    name = re.fullmatch(r"(?:TAPO\s+)?(C\d{2,3}[A-Z0-9-]{0,8}|TC70)(?:\s+.*)?", model.strip().upper()[:96])
    if not name:
        return {"supported": False}
    variant = name[1]
    build = re.match(r"^(\d{1,3}\.\d{1,3}(?:\.\d{1,5})?)\b", firmware.strip()[:128])
    # Do not select a lens on a multi-channel camera implicitly.
    return {
        "supported": True,
        "variant": variant,
        "version": build[1] if build else None,
        "controls": ["privacy"] if variant == "TC70" else ["indicator", "night", "tracking", "privacy"],
        "quality": "check-codec" if variant.startswith("C26") else "auto",
    }


OPTIONS = {
    "indicator": ("on", "off"),
    "night": ("auto", "on", "off"),
    "tracking": ("on", "off"),
    "privacy": ("on", "off"),
}


def review(info, readings, writable):
    if not info["supported"] or not isinstance(readings, dict):
        raise ValueError("camera")
    result = {}
    for key in info["controls"]:
        val = readings.get(key)
        if val in OPTIONS[key]:
            result[key] = val
    # Privacy can make a camera unreachable until it is enabled through
    # a separate channel. Expose its state only.
    editable = [] if not writable or result.get("privacy") != "off" else [
        key for key in result if key != "privacy"
    ]
    return dict(values=result, editable=editable)


def plan(info, readings, key, previous, value, writable):
    status = review(info, readings, writable)
    if (key not in status["editable"] or previous != status["values"][key]
            or value not in OPTIONS[key] or previous == value):
        raise ValueError("setting")
    return {"field": key, "value": value}


def assess(sources):
    """Recommend a preview from fresh negotiated video on this camera."""
    recent = {s["profile"]: s for s in sources if s.get("fresh", True) is True
              and s["ageMs"] is not None and 0 <= s["ageMs"] < 2500
              and s["codec"] in (264, 265)}
    main = recent.get(1)
    low = recent.get(2)
    if not main:
        advice = "low" if low else "unavailable"
    elif main["codec"] == 265:
        advice = "low-direct" if low and low["codec"] == 264 else "convert"
    else:
        advice = "auto"
    rate = main["bitrateKbps"] if main else 0
    daily = rate * 86400 / 8000000 if rate > 0 else None
    return {"advice": advice, "dailyGB": round(daily, 1) if daily else None,
            "weeklyGB": round(daily * 7, 1) if daily else None}
