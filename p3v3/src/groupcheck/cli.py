"""groupcheck: report directory users who are missing the groups their department needs.

Exit codes: 0 = everyone has their groups, 1 = something is missing, 2 = the check couldn't run.
"""
import argparse, csv, json, logging, os, sys, tomllib, urllib.request, urllib.error

log = logging.getLogger("groupcheck")

def parse_args(argv=None):
    p = argparse.ArgumentParser(prog="groupcheck", description=__doc__.splitlines()[0])
    p.add_argument("--config", default=os.environ.get("GROUPCHECK_CONFIG", os.path.expanduser("~/.config/groupcheck/config.toml")),
                   help="settings file (default: $GROUPCHECK_CONFIG or %(default)s)")
    p.add_argument("--department", help="check one department only")
    p.add_argument("--format", choices=["text", "csv", "json"], default="text")
    p.add_argument("-v", "--verbose", action="store_true", help="log debug details")
    return p.parse_args(argv)

def setup_logging(log_file, verbose):
    handlers = [logging.StreamHandler(sys.stderr), logging.FileHandler(log_file)]
    logging.basicConfig(level=logging.DEBUG if verbose else logging.INFO, handlers=handlers,
                        format="%(asctime)s %(levelname)s %(name)s %(message)s")

def get_users(cfg, department):
    url = cfg["directory_url"] + "/users" + (f"?department={department}" if department else "")
    token = open(cfg["token_file"]).read().strip()
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    log.debug("GET %s", url)
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.load(r)

def main(argv=None):
    args = parse_args(argv)
    try:
        with open(args.config, "rb") as f:
            cfg = tomllib.load(f)
    except (OSError, tomllib.TOMLDecodeError) as e:
        print(f"groupcheck: can't read settings from {args.config}: {e}", file=sys.stderr)
        return 2                              # 2 = couldn't run, never 1 (which means 'found problems')
    setup_logging(cfg.get("log_file", "groupcheck.log"), args.verbose)
    try:
        users = get_users(cfg, args.department)
    except (urllib.error.URLError, OSError) as e:
        log.error("couldn't read the directory: %s", e)
        return 2
    log.info("checking %d users%s", len(users), f" in {args.department}" if args.department else "")

    missing = []
    for u in users:
        if not u["enabled"]:
            continue
        need = ["all-staff"] + cfg["roles"].get(u["department"], [])
        for g in need:
            if g not in u["groups"]:
                missing.append({"username": u["username"], "department": u["department"], "missing": g})

    if args.format == "json":
        print(json.dumps(missing, indent=2))
    elif args.format == "csv":
        w = csv.DictWriter(sys.stdout, ["username", "department", "missing"]); w.writeheader(); w.writerows(missing)
    else:
        for m in missing:
            print(f"{m['username']:<20} {m['department']:<10} missing {m['missing']}")
    log.info("%d missing group(s)", len(missing))
    return 1 if missing else 0

if __name__ == "__main__":
    sys.exit(main())
