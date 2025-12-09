def safe_append(lst, item):
    new_lst = lst.copy()
    new_lst.append(item)
    return new_lst


if __name__ == "__main__":
    print("Testing safe_append...")
    original = [1, 2, 3]
    result = safe_append(original, 4)

    print(f"Originl: {original} (ID:{id(original)})")
    print(f"result: {result} (ID:{id(result)})")

    assert original == [1, 2, 3], "ERROR: Original List was modified!"
    assert result == [1, 2, 3, 4], "ERROR: Original List was incorrect!"
    assert id(original) != id(result), "Error: Objects should be diffrent!"

    print("ALL TESTS PASSED")
