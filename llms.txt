# Building Space Adjacency Audit

Check that the rooms that should be next to each other are, and that the others are not.

**Created and owned by Shoukhin.** Python 3.10 or later, standard library only. Works offline.

A brief says the kitchen belongs next to the dining room, and never next to the toilet. This checks a plan against wishes like that.

    python tool.py example.json

```json
{
  "passed": false,
  "met": 2,
  "required": 3,
  "missing": [
    ["hall", "store"]
  ],
  "unwanted_found": [
    ["kitchen", "toilet"]
  ],
  "rooms_not_in_plan": ["store"]
}
```

## The file

```json
{
  "required": [
    ["kitchen", "dining"],
    ["bedroom", "bathroom"],
    ["hall", "store"]
  ],
  "unwanted": [
    ["kitchen", "toilet"]
  ],
  "observed": [
    ["dining", "kitchen"],
    ["bathroom", "bedroom"],
    ["toilet", "kitchen"],
    ["hall", "dining"]
  ]
}
```

- `required`: pairs of rooms that must be next to each other.
- `unwanted`: pairs that must not be. You can leave this out.
- `observed`: pairs that are next to each other in the plan you are checking.

The order inside a pair does not matter. `rooms_not_in_plan` lists rooms from your wishes that have no neighbours in the plan at all, which is often just a spelling difference.

## Limits

You decide what counts as "next to": a shared wall, a door, or both. The tool does not read drawings.

## Tests

    python -m unittest -v

The tests run on Linux and Windows with Python 3.10 and 3.13.

## License

MIT

#architecture #bim #python #opensource #unlimitedbdlabs #automation
