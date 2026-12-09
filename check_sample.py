"""Local test for main.py: runs the kit's public examples through standard
input and through the grader's file layout (/input/<id>.in to
/output/<id>.out), compares with the kit's reference outputs, and runs the
hand-made sample."""

import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.expanduser(
    "~/workspace/make-fun/knapsack-blitz/u-hamsyh-0-1-knapsack-blitz-"
    "fastest-solver-wins-ccf0b313-kit"
)
MAIN = os.path.join(HERE, "main.py")
CASES = ["ex1-brief", "ex2-brief", "ex3-edges", "p1-practice"]


def expected(case_id):
    with open(os.path.join(KIT, "examples", "reference", case_id + ".out")) as f:
        return f.read().strip()


def run_stdin(case_id):
    with open(os.path.join(KIT, "examples", "input", case_id + ".in"), "rb") as f:
        data = f.read()
    proc = subprocess.run(
        [sys.executable, MAIN], input=data, capture_output=True, timeout=30
    )
    if proc.returncode != 0:
        return False, proc.stderr.decode()[:500]
    got = proc.stdout.decode().strip()
    return got == expected(case_id), "got %r" % got


def run_file_mode(case_id):
    try:
        os.makedirs("/input", exist_ok=True)
        os.makedirs("/output", exist_ok=True)
        src = os.path.join(KIT, "examples", "input", case_id + ".in")
        dst = os.path.join("/input", case_id + ".in")
        out = os.path.join("/output", case_id + ".out")
        shutil.copy(src, dst)
        if os.path.exists(out):
            os.remove(out)
        proc = subprocess.run(
            [sys.executable, MAIN],
            stdin=subprocess.DEVNULL,
            capture_output=True,
            timeout=30,
        )
        if proc.returncode != 0:
            return False, proc.stderr.decode()[:500]
        with open(out) as f:
            got = f.read().strip()
        return got == expected(case_id), "got %r" % got
    finally:
        for p in (os.path.join("/input", case_id + ".in"),
                  os.path.join("/output", case_id + ".out")):
            if os.path.exists(p):
                os.remove(p)


def main():
    ok = True
    for case_id in CASES:
        for mode, fn in (("stdin", run_stdin), ("file", run_file_mode)):
            passed, detail = fn(case_id)
            print(case_id, mode, "PASS" if passed else "FAIL",
                  detail if not passed else "")
            ok = ok and passed
    proc = subprocess.run(
        [sys.executable, MAIN, os.path.join(HERE, "sample.txt")],
        capture_output=True, timeout=30,
    )
    got = proc.stdout.decode().strip()
    print("sample.txt", "PASS" if got == "70" else "FAIL", "got", got)
    ok = ok and got == "70"
    print("ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
