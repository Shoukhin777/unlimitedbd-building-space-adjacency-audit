def fields(data, required, optional=()):
    if not isinstance(data, dict):
        raise ValueError("the file must hold a JSON object")
    missing, extra = set(required) - set(data), set(data) - set(required) - set(optional)
    if missing:
        raise ValueError("missing: " + ", ".join(sorted(missing)))
    if extra:
        raise ValueError("unknown: " + ", ".join(sorted(map(str, extra))))


def links(items, name):
    """Pairs of room names. The order inside a pair does not matter."""
    if not isinstance(items, list) or len(items) > 20000:
        raise ValueError(f"{name} must be a list of at most 20000 pairs")
    for pair in items:
        if not isinstance(pair, list) or len(pair) != 2 or not all(isinstance(r, str) and r.strip() for r in pair) or pair[0] == pair[1]:
            raise ValueError(f"each entry in {name} needs two different room names")
    return {tuple(sorted(pair)) for pair in items}


def evaluate(data):
    fields(data, ["required", "observed"], ["unwanted"])
    required, observed = links(data["required"], "required"), links(data["observed"], "observed")
    unwanted = links(data.get("unwanted", []), "unwanted")
    if required & unwanted:
        raise ValueError("a pair is both required and unwanted: " + " and ".join(min(required & unwanted)))
    drawn = {room for pair in observed for room in pair}
    asked = {room for pair in required | unwanted for room in pair}
    missing, clashes = required - observed, unwanted & observed
    return {"passed": not missing and not clashes, "met": len(required & observed), "required": len(required),
            "missing": [list(p) for p in sorted(missing)], "unwanted_found": [list(p) for p in sorted(clashes)],
            "rooms_not_in_plan": sorted(asked - drawn)}
