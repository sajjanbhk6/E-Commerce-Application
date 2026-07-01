def add(a, b):
    return a + b


if __name__ == "__main__":
    # Basic test block
    result = add(2, 3)
    assert result == 5, f"Expected 5, got {result}"
    print(f"add(2, 3) = {result}")

    result = add(-1, 1)
    assert result == 0, f"Expected 0, got {result}"
    print(f"add(-1, 1) = {result}")

    result = add(0, 0)
    assert result == 0, f"Expected 0, got {result}"
    print(f"add(0, 0) = {result}")

    print("All tests passed!")
