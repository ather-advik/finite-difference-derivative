from __future__ import annotations

def solve(f,x,h):
    if h<=0: raise ValueError("step must be positive")
    return (f(x+h)-f(x-h))/(2*h)
