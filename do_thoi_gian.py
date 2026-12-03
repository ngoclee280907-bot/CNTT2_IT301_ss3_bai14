import timeit
import platform
import ma_xac_thuc as m

print("Python:", platform.python_version())
print("May:", platform.machine())

original = m.otp_value_v1
calls = 0

def counted(*args):
    global calls
    calls += 1
    return original(*args)

for n in [100, 200, 400, 800, 1000000, 1000000000]:
    t1 = timeit.timeit(
        lambda: m.otp_value_v1(123457, n, 999983),
        number=1000
    ) / 1000

    t2 = timeit.timeit(
        lambda: m.otp_value_v2(123457, n, 999983),
        number=1000
    ) / 1000

    calls = 0
    m.otp_value_v1 = counted
    m.otp_value_v1(123457, n, 999983)
    m.otp_value_v1 = original

    print(f"n={n}: GP1={t1:.9f}s, GP2={t2:.9f}s, calls={calls}")