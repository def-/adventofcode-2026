#!/usr/bin/env python3
import sys, collections, math

def pw(code: str, start: int, length: int) -> str:
    i = 0
    while True:
        i += 1
        code += code[i-1:i*2-1][::-1]
        if len(code) >= start - 1 + length:
            return code[start-1:start-1+length]

def char(code: str, p: int) -> str:
    while p >= len(code):
        m = p - len(code)
        i = (math.isqrt(8*m+1) + 1) // 2
        p = 2*i - 2 - (m - i * (i-1) // 2)
    return code[p]

def pw2(code: str, start: int, length: int) -> str:
    return "".join(char(code, p) for p in range(start - 1, start - 1 + length))

print(pw("abcde", 60, 8)) # sample
print(pw("rqfdhsgw", 1298, 16)) # part 1
print(pw2("rqfdhsgw", 100_000_000_001_298, 16)) # part 2
