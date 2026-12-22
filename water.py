"""Open water and vegetation moisture."""

from statistics import mean


def indices(obs):
    if obs is None:
        return None
    green, nir, swir = obs
    if not all(0 <= x <= 1 for x in obs):
        raise ValueError("Scale reflectance first")
    if min(green+swir,nir+swir) == 0:
        return None
    return (green-swir)/(green+swir), (nir-swir)/(nir+swir)


def analyze(data):
    threshold, side = data["water_cutoff"], data["resolution_m"]
    if not -1 <= threshold <= 1 or not 0 < side <= 10000:
        raise ValueError("Check grid parameters")
    seen, changes, moisture, checks, excluded = set(), [], [], [], 0
    for p in data["pixels"]:
        if p["id"] in seen:
            raise ValueError("Duplicate pixel")
        seen.add(p["id"])
        a,b = indices(p["before"]),indices(p["after"])
        if a is None or b is None:
            excluded += 1
            continue
        first,last = a[0]>threshold,b[0]>threshold
        changes.append(int(last)-int(first))
        if not first and not last:
            moisture.append(b[1]-a[1])
        if p.get("field_water") is not None:
            checks.append(last==p["field_water"])
    if not changes:
        raise ValueError("No comparable observations")
    return {"valid":len(changes), "excluded":excluded,
            "new_water_m2":changes.count(1)*side**2, "lost_water_m2":changes.count(-1)*side**2,
            "net_water_m2":sum(changes)*side**2,
            "stable_land_mean_ndmi_change":round(mean(moisture),4) if moisture else None,
            "field_agreement":round(mean(checks),4) if checks else None, "checks":len(checks)}

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
