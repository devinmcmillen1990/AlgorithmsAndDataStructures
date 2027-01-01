[Back to Algorithms](../README.md)

# Fast Fourier Transform

Convolution combines all pairs of entries whose indices sum to the same output position. Directly multiplying two long lists takes quadratic work. The fast Fourier transform (FFT) evaluates both coefficient lists at the same roots of unity, multiplies corresponding values and transforms back.

## Worked example

```text
A = [1, 2]      B = [3, 4]
position 0      1 × 3           =  3
position 1      1 × 4 + 2 × 3   = 10
position 2              2 × 4   =  8

pad to four slots → FFT of each → multiply → inverse FFT → [3, 10, 8, 0]
```

Zero padding to at least n + m − 1 positions keeps high coefficients from wrapping around. A radix-2 transform combines even and odd powers. At each stage, multiply the odd half by a complex phase and form the sum and difference with the even half. The inverse uses the opposite angle and divides by the transform length. There are log₂ N stages of O(N) work.

These exercises use small integer inputs. The implementation rounds floating-point results and checks the residual error. Rounding is unsuitable for arbitrary precision or huge coefficients. For short inputs direct multiplication is often cheaper.

[Step through an example](../explorer.html#fast_fourier_transform) in a browser from a local copy. The [shared Python implementation](./fast_fourier_transform.py) contains the reusable operations.

## Problems

| Problem | Key idea |
| --- | --- |
| [Multiply Long Decimal Strings](./01_large_product/README.md) | Reverse the digits so the index is the power of ten |
| [Count Pairs by Total](./02_pair_totals/README.md) | Use scores as indices and frequencies as coefficients |
| [Align a Sensor Template](./03_sensor_alignment/README.md) | Reverse the template before convolution to compute every sliding dot product |

## Running the code

From the repository root, run the [tests](./tests.py) for all three problems.

```shell
python algorithms/fast_fourier_transform/tests.py
```

Run the story example to see two inputs in action.

```shell
python algorithms/fast_fourier_transform/03_sensor_alignment/sensor_alignment.py
```
