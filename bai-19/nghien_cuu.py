"""Compare nested and flat Python lists for a 200 x 50 parking lot."""

import platform
import sys
import timeit


def main():
    rows, cols = 200, 50
    nested = [[None] * cols for _ in range(rows)]
    flat = [None] * (rows * cols)
    row, col = rows - 1, cols - 1
    reads = 1_000_000
    repeats = 5

    nested_size = sys.getsizeof(nested) + sum(sys.getsizeof(line) for line in nested)
    flat_size = sys.getsizeof(flat)
    nested_times = timeit.Timer(
        "nested[row][col]",
        globals={"nested": nested, "row": row, "col": col},
    ).repeat(repeat=repeats, number=reads)
    flat_times = timeit.Timer(
        "flat[row * cols + col]",
        globals={"flat": flat, "row": row, "col": col, "cols": cols},
    ).repeat(repeat=repeats, number=reads)

    print(f"Python: {platform.python_version()} ({platform.python_implementation()})")
    print(f"Môi trường: {platform.platform()}")
    print(f"Kích thước bãi: {rows} x {cols}")
    print(f"Bộ nhớ list lồng nhau: {nested_size:,} bytes")
    print(f"Bộ nhớ list phẳng: {flat_size:,} bytes")
    print(f"Đọc cùng một ô {reads:,} lần (tốt nhất trong {repeats} lượt):")
    print(f"  List lồng nhau: {min(nested_times):.6f} giây")
    print(f"  List phẳng:     {min(flat_times):.6f} giây")


if __name__ == "__main__":
    main()
