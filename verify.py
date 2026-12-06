"""Replay the explicit witness and verify its independent seven-bit partitions."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
EXPECTED = "88fb48e155fa2f4c360a53bcc279bd618c933d036ebcdf4b8994c79df6b84c15"
SPEC = {
    "A": (0,79,46,"8808888888088808aa2aaaaaaa2aaafb"),
    "B": (79,23,52,"8808888888088808aa2aaaaaabfbabfb"),
    "C": (23,55,12,"000000000000000001d1010001d10100"),
    "D": (55,78,34,"440444444404440445d5455544044404"),
    "E": (55,12,16,"100010001000100011d1111110001000"),
    "F": (12,14,20,"50005000500050005000505550005000"),
    "G": (14,71,60,"67f7677767f767f74404444444044404"),
    "H": (71,76,42,"33f3333333f333f31000100010001000"),
    "I": (71,42,50,"27f7277727f727f70404040004040404"),
}
PLAN = "A 9 B 1 b 9 B 1 C 1 D 9 d 1 E 9 F 9 G 1 H 9 h 1 I".split()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def main():
    # Direct check: no partition or precomputed vertices are used.
    word = (Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "transitions.txt").read_text(encoding="ascii").strip()
    require(re.fullmatch(r"[1-9]{511}", word), "expected exactly 511 direction labels 1--9")
    directions = list(map(int, word))
    require(all(abs(a-b)==1 for a,b in zip(directions,directions[1:])), "nonadjacent transition indices")
    vertex = 0
    seen = {vertex}
    for d in directions:
        vertex ^= 1 << (d-1)
        require(vertex not in seen, "repeated vertex")
        seen.add(vertex)
    require(seen == set(range(512)), "incomplete cube coverage")
    require(vertex == 84, "incorrect endpoint")
    require(sha256(word.encode("ascii")).hexdigest() == EXPECTED, "not the published witness")

    # A second route checks the short-word proof using explicit sets.
    words = dict(line.split() for line in (ROOT / "blocks.txt").read_text(encoding="ascii").splitlines())
    require(set(words)==set(SPEC), "unexpected block names")
    sets = {}
    for name, (start,end,size,mask) in SPEC.items():
        w = words[name]
        require(re.fullmatch(r"[2-8]+", w), f"invalid block {name}")
        u = start
        visited = {u}
        for d in map(int,w):
            u ^= 1 << (d-2)
            require(u not in visited, f"repeated inner state in {name}")
            visited.add(u)
        require((u,len(visited),sum(1 << k for k in visited)) == (end,size,int(mask,16)), f"block {name} differs from table")
        sets[name]=visited
    for group in ("ACFI","BDH","BEG"):
        require(all(sets[a].isdisjoint(sets[b]) for a,b in combinations(group,2)), f"{group}: not disjoint")
        require(set.union(*(sets[a] for a in group)) == set(range(128)), f"{group}: incomplete")
    u = x1 = x9 = 0
    fibers = {(0,0):[], (0,1):[], (1,0):[], (1,1):[]}
    expanded = []
    for token in PLAN:
        if token == "1":
            x1 ^= 1
            expanded.append(token)
        elif token == "9":
            x9 ^= 1
            expanded.append(token)
        else:
            name = token.upper()
            start,end = SPEC[name][:2]
            forward = token == name
            require(u == (start if forward else end), "disconnected inner blocks")
            u = end if forward else start
            fibers[(x1,x9)].append(name)
            expanded.append(words[name] if forward else words[name][::-1])
    require(fibers == {(0,0):list("ACFI"), (0,1):list("BEG"), (1,0):list("BDH"), (1,1):list("BDH")}, "incorrect fiber assignment")
    require("".join(expanded) == word, "block expansion differs from witness")
    print("Verified: 511 flips, 512 distinct vertices, 510 valid adjacent flip pairs, endpoint 84.")
    print("Verified all nine masks, three disjoint partitions, and four cube fibers.")

if __name__ == "__main__":
    main()
