# finite-difference-derivative

Estimate a first derivative with the centered finite-difference formula.

## Python API

```python
from finite_difference_derivative import solve
estimate = solve(function, x, h)
```

`x` is the evaluation point and `h` is a positive step size. The estimate is `(f(x + h) - f(x - h)) / (2h)`.

```python
from finite_difference_derivative import solve
print(solve(lambda x: x*x, 3, 0.01))  # approximately 6
```

The centered formula has truncation error that depends on `h`; extremely small steps can also amplify floating-point error.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
