#!/usr/bin/env python3
import sys, collections
def part1(word: str) -> tuple[int, int]:
    loc = {}
    for line in sys.stdin:
        name, rest = line.strip().split(" is ")
        if rest.startswith("at "):
            x, y = rest[3:].split(",")
            loc[name] = lambda x=x, y=y: (int(x), int(y))
        elif "between " in rest:
            x, y = rest[8:].split(" and ")
            loc[name] = lambda x=x, y=y: tuple((a + b) // 2 for a, b in zip(loc[x](), loc[y]()))
        else:
            coords, other = rest.split(" from ")
            x, y = coords.split(",")
            loc[name] = lambda other=other, x=x, y=y: tuple(a + b for a, b in zip(loc[other](), (int(x), int(y))))
    return loc[word]()

def part2(word: str) -> None:
    seen = set()
    def pos(n: str) -> tuple[str, str]:
        if n not in seen:
            seen.add(n)
            print(f"(declare-const {n}.x Real) (declare-const {n}.y Real)")
        return f"{n}.x", f"{n}.y"
    num = lambda v: f"(- {-int(v)})" if int(v) < 0 else str(int(v))
    for line in sys.stdin:
        name, rest = line.strip().split(" is ")
        if rest.startswith("at "):
            for a, b in zip(pos(name), rest[3:].split(",")):
                print(f"(assert (= {a} {num(b)}))")
        elif "between " in rest:
            x, y = rest[8:].split(" and ")
            for a, b, c in zip(pos(name), pos(x), pos(y)):
                print(f"(assert (= (* 2 {a}) (+ {b} {c})))")
        else:
            coords, other = rest.split(" from ")
            for a, b, c in zip(pos(name), pos(other), coords.split(",")):
                print(f"(assert (= {a} (+ {b} {num(c)})))")
    print(f"(check-sat) (get-value ({' '.join(pos(word))}))")

#print(part1("SHOVEL"))
part2("X") # ./day7.py < day7.in | z3 -in
