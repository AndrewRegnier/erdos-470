"""Index local mathematical declarations and check their transitive Lean imports."""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import tempfile
import tarfile

ROOT = Path(__file__).resolve().parent
PIN = "0df444a360eaa60ab8c11dca51a86af692955474"
MATHLIB = Path(os.environ.get("ERDOS470_MATHLIB", Path.home()/".cache"/"lefttosolve470"/("mathlib4-"+PIN)))
RECORD = ROOT/"checks.json"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
ROLES = {
    "witness": "Excess SuccessorPowerWitness FactorDesign ResidueWitness AffineGapWitness MixedRadixExcess RoughCoreGap Core105LargeGap FourNearBounds FourNearExclusion GapTailCoprime",
    "primitive": "PowerCrossing AnchorRetention PrimeDenominatorDescent PrimitiveReduction SmallExcessDescent ExceptionalPowers CarryBoundary SmallPrimeBoundary PrimitivePseudoIndex PrimitiveExcess PrimitiveCarryGap PrimitiveLastGap CoprimeCoreObstruction AnchorExcessTwo",
    "subset sums": "CarryDescent TernaryCarryInterval PrimeGraphBand DivisorIntervals BlockExcess FirstGapLayers ReciprocalObstruction CarryLayers DivisorLayerDigits PrimePowerCarry ProperPowerCoverage LocalCarryCoverage CofactorCoverage LastGapBudget CoveredCoreExclusion CofactorStrideLift AdjacentDigitLayers CloseDigitLayers FarEndpointDigits PairProductDigits TerminalFringe",
    "density and multipliers": "PrimeFlipDensity PrimeFlipCertificate Multipliers MultiplierGap MultiplierThreshold BandDecrement OverlapExcess ApproximateTarget DensityReduction ResidueCount ProgressionDensity SharpMultiplierDensity SquarefreeMultiplierDensity",
    "congruences": "MixedProductOrder CommonSigmaModulus MixedSupportCost MixedFifthQuartic RepunitLeadingProduct ExcessThreeLehmer PrimeColumnRotation RepunitLengthSpacing MersenneRotation PrimeSuccessorPowers SuccessorSupportedSigma OddPartPrimeBudget AffineTailSquare SingleKernelSieve DominantThreeCongruence FourthPowerSuccessor PrimeSquareCongruence PrimeSquareObstruction PowerExcessCongruence PrimeExcessPowers SquareClass SquareExcessThree TwinSquareExcess TwinDivisorSum TwinOrbitSieve AnchorLastGap UnitPrefixDeficiency CoveredSquareObstruction TwoLastGaps ClosePrimeSpread CloseSpreadVariance BalancedFourCoefficients CloseTailRank",
    "completion": "TernaryCrossing LastPrimeExcessUniqueness PrimePowerDeficiency PrimePowerCompletion SquarePrimeCompletion SquareSuccessorSemiprime",
    "abundancy and support": "SquareIndexLimit HigherPowerOddPart HigherPowerProduct MersenneOrderBudget OddPartSizeBudget SquarefreeAbundancy MersenneBound RoughAbundance SaturatedIndex IndexInterval IndexSeparation CoprimeSupportBound EffectiveSupportSplit",
}


def role(mod):
    return next((k for k,v in ROLES.items() if mod in v.split()), "other")


def declarations(src):
    # All current public theorems use unindented commands in namespace OddWeird.
    namespace = []
    for i,line in enumerate(src.splitlines()):
        if line.startswith("namespace "):
            namespace.append(line.split()[1])
        elif namespace and line.strip() == "end "+namespace[-1]:
            namespace.pop()
        m = re.match(r"^(?:theorem|lemma) ([\w.]+)", line)
        if m:
            yield i+1, ".".join(namespace+[m[1]])


def doctor():
    if (MATHLIB/".git").exists():
        head = subprocess.check_output(["git", "rev-parse", "HEAD"],cwd=MATHLIB,text=True).strip()
        subprocess.run(["git","diff","--quiet","HEAD","--","Mathlib","lake-manifest.json","lean-toolchain","lakefile.lean"],cwd=MATHLIB,check=True)
        if head != PIN:
            raise SystemExit("mathlib revision mismatch")
    else:
        archive = MATHLIB.parent/"mathlib.tar.gz"
        if hashlib.sha256(archive.read_bytes()).hexdigest() != "4906567b829fea7e354022c603aeebead7dd2f4ad1a39a91cc42ffae5de46326":
            raise SystemExit("archive digest mismatch; use the pinned git checkout")
        checked = 0
        with tarfile.open(archive) as tar:
            for member in tar:
                rel = member.name.removeprefix("mathlib4-"+PIN+"/")
                if not member.isfile() or not (rel.endswith(".lean") or rel in ("lean-toolchain","lake-manifest.json")):
                    continue
                if tar.extractfile(member).read() != (MATHLIB/rel).read_bytes():
                    raise SystemExit("source mismatch: "+rel)
                checked += 1
        if not checked:
            raise SystemExit("no pinned sources compared")
        print(f"{checked} Lean sources and project inputs match the pinned archive")
    print("mathlib",PIN,"toolchain",(MATHLIB/"lean-toolchain").read_text().strip())
    cache = MATHLIB.parent
    for p in sorted(cache.glob("*.json")):
        if "lease" not in p.name:
            print("cache JSON:",p)
    for p in sorted(cache.glob("*.log")):
        print("log:",p)


def search_status():
    """Report checkpoint snapshots; a finished mask alone does not prove exclusion."""
    cache = Path.home()/".cache"/"lefttosolve470"
    checkpoints = sorted(p for pattern in ("symbolic*.json", "cofactor*.json", "variable*.json", "fringe*.json")
                         for p in cache.glob(pattern) if p.is_file())
    # Inspect arguments privately and print only PIDs whose checkpoint argument matches.
    processes = []
    result = subprocess.run(["ps", "-axo", "pid=,command="], text=True, capture_output=True)
    if result.returncode == 0:
        for line in result.stdout.splitlines():
            try:
                pid, command = line.strip().split(None, 1)
                argv = shlex.split(command)
                if not argv or not re.fullmatch(r"(?:python(?:[0-9.]+)?|pypy[0-9.]*)", Path(argv[0]).name.lower()):
                    continue
                for i, arg in enumerate(argv):
                    value = argv[i+1] if arg == "--checkpoint" and i+1 < len(argv) else (
                        arg.split("=", 1)[1] if arg.startswith("--checkpoint=") else None)
                    if value:
                        checkpoint = Path(value).expanduser()
                        if not checkpoint.is_absolute():
                            # Resolve relative arguments against the process's actual cwd.
                            cwd_info = subprocess.run(["lsof", "-a", "-p", pid, "-d", "cwd", "-Fn"],
                                                      text=True, capture_output=True)
                            cwd = next((line[1:] for line in cwd_info.stdout.splitlines()
                                        if line.startswith("n/")), None)
                            if cwd is None:
                                continue
                            checkpoint = Path(cwd)/checkpoint
                        processes.append((int(pid), checkpoint.resolve()))
            except (ValueError, OSError):
                continue
    def last_line(path):
        if not path.exists():
            return None
        with path.open(errors="replace") as f:
            return next((line.strip() for line in reversed(f.readlines()) if line.strip()), None)
    for path in checkpoints:
        try:
            state = json.loads(path.read_text())
            P = state["P"]
            small = [n for n in range(3, P+1, 2)
                     if all(n % d for d in range(3, int(n**0.5)+1, 2))]
            sector, required = state.get("sector"), state.get("required_prime")
            expected = {mask for mask in range(1, 1 << len(small))
                        if bin(mask).count("1") >= 6 and (sector is None or mask == sector)
                        and (required is None or any(p == required and mask & (1 << i)
                                                     for i, p in enumerate(small)))}
            finished = set(state["finished"])
            unresolved = state.get("stats", {}).get("unresolved", 0)
            print(f"{path.name}: P={P} sector={sector} required_prime={required} "
                  f"masks={len(finished & expected)}/{len(expected)} unresolved={unresolved}")
            if finished - expected:
                print(f"  unexpected finished masks: {len(finished - expected)}")
            digest = state.get("digest", "unknown")
            archived = cache/"symbolic-sources"/digest
            print(f"  digest: {digest}" + (f"; archived sources: {archived}" if archived.is_dir() else "; archived sources not found"))
            pids = [str(pid) for pid, checkpoint in processes if checkpoint == path.resolve()]
            print("  live Python PID: " + (", ".join(pids) if pids else "none found"))
            log = last_line(path.with_suffix(".log"))
            if log:
                print(f"  last log line: {log}")
        except (OSError, ValueError, KeyError, TypeError) as exc:
            print(f"{path.name}: cannot read checkpoint: {exc}")
    log = last_line(cache/"symbolic31.log")
    if log and not any(p.stem == "symbolic31" for p in checkpoints):
        print(f"symbolic31.log (log only): {log}")
    if not checkpoints and not log:
        print("No symbolic search checkpoints or P31 log found.")


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["find","show","check","doctor","status"])
    parser.add_argument("query", nargs="?", default="")
    args = parser.parse_args()
    if args.action == "status":
        search_status()
        return
    if args.action == "doctor":
        doctor()
        return
    top = sorted(ROOT.glob("*.lean"))
    files = {p.stem:p.read_text() for p in top}
    for directory in (ROOT/"subproblems", ROOT/"subproblems"/"explore"):
        for source in sorted(directory.glob("*.lean")):
            if source.stem not in files:
                files[source.stem] = source.read_text()
    def imports(mod):
        return [s for s in re.findall(r"^import (\S+)",files[mod],re.M) if s in files]
    def digest(mod):
        data = [PIN, files[mod], *(digest(dep) for dep in imports(mod))]
        return hashlib.sha256("\0".join(data).encode()).hexdigest()
    records = json.loads(RECORD.read_text()) if RECORD.exists() else {}
    chosen = []
    for source in top:
        mod = source.stem
        src = files[mod]
        for line,name in declarations(src):
            if args.query.lower() not in (role(mod)+" "+mod+" "+name).lower():
                continue
            if args.action in ("find","show"):
                status = "checked" if records.get(mod,{}).get("digest")==digest(mod) else "unaudited"
                print(f"{role(mod)} | {status} | {name} | {mod}.lean:{line}")
                if args.action == "show":
                    statement = "\n".join(src.splitlines()[line-1:]).split(" := by",1)[0]
                    print(statement+"\n")
            if mod not in chosen:
                chosen.append(mod)
    if not chosen:
        parser.error("no matching declarations")
    if args.action in ("find","show"):
        return
    env = dict(os.environ)
    env["PATH"] = str(Path.home()/".elan/bin")+os.pathsep+env.get("PATH","")
    if (MATHLIB/"lean-toolchain").read_text().strip() != "leanprover/lean4:v4.33.1":
        raise SystemExit("wrong Lean toolchain")
    if (MATHLIB/".git").exists():
        revision = subprocess.check_output(["git","rev-parse","HEAD"],cwd=MATHLIB,text=True).strip()
        if revision != PIN:
            raise SystemExit("wrong mathlib revision")
    elif MATHLIB.name != "mathlib4-"+PIN:
        raise SystemExit("use the documented pinned archive or git checkout")
    paths = subprocess.check_output(["lake","env","printenv","LEAN_PATH"],cwd=MATHLIB,env=env,text=True).strip()
    lean = subprocess.check_output(["lake","env","which","lean"],cwd=MATHLIB,env=env,text=True).strip()
    with tempfile.TemporaryDirectory(prefix="erdos470-audit-") as tmp:
        env["LEAN_PATH"] = tmp+os.pathsep+paths
        done = set()
        def build(mod):
            if mod in done:
                return
            for dep in imports(mod):
                build(dep)
            target = Path(tmp)/(mod+".lean")
            target.write_text(files[mod])
            names = [name for _,name in declarations(files[mod])]
            with target.open("a") as f:
                for name in names:
                    print("\n#print axioms "+name,file=f)
            result = subprocess.run([lean,"-o",mod+".olean",target.name],cwd=tmp,env=env,
                                    text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            if result.returncode:
                raise SystemExit(result.stdout)
            axioms = {}
            for name in names:
                match = re.search("'"+re.escape(name)+r"' depends on axioms: \[([^\]]*)\]",result.stdout)
                if match:
                    deps = sorted(set(re.split(r",\s*", match[1].strip())))
                elif "'"+name+"' does not depend on any axioms" in result.stdout:
                    deps = []
                else:
                    raise SystemExit("no axiom report for "+name+"\n"+result.stdout)
                if set(deps)-ALLOWED:
                    raise SystemExit(f"{name} has unexpected axioms {deps}")
                axioms[name] = deps
            lock = Path(tempfile.gettempdir())/("erdos470-checks-"+hashlib.sha256(str(ROOT).encode()).hexdigest()+".lock")
            with lock.open("w") as guard:
                fcntl.flock(guard, fcntl.LOCK_EX)
                latest = json.loads(RECORD.read_text()) if RECORD.exists() else {}
                latest[mod] = dict(digest=digest(mod),axioms=axioms)
                pending = RECORD.with_suffix(".tmp")
                pending.write_text(json.dumps(latest,indent=2,sort_keys=True)+"\n")
                pending.replace(RECORD)
            print(f"{mod}: checked {len(names)} theorems",flush=True)
            done.add(mod)
        for mod in chosen:
            build(mod)


if __name__ == "__main__":
    run()
