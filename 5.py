import math


def safe_apply(func, data):
    results = []
    errors = []

    for element in data:
        try:
            result = func(element)
            results.append(result)
        except Exception as e:
            errors.append((element, type(e).__name__))

    return results, errors


if __name__ == "__main__":
    sqrt_lambda = lambda x: math.sqrt(float(x))

    test_data = ['4', '16', 'text', '-25', '9.0']

    results, errors = safe_apply(sqrt_lambda, test_data)

    print("Успешные результаты:")
    for i, result in enumerate(results):
        print(f"  {test_data[i]} -> {result:.2f}")

    print("\nОшибки:")
    for element, error_type in errors:
        print(f"  {element} -> {error_type}")


def safe_apply_detailed(func, data):
    results = []
    errors = []

    for element in data:
        try:
            result = func(element)
            results.append((element, result))
        except ValueError as e:
            errors.append((element, f"ValueError: {e}"))
        except TypeError as e:
            errors.append((element, f"TypeError: {e}"))
        except Exception as e:
            errors.append((element, f"{type(e).__name__}: {e}"))

    return results, errors


print("\n" + "=" * 50)
print("Детализированная версия:")
results_detailed, errors_detailed = safe_apply_detailed(sqrt_lambda, test_data)

print("Успешные результаты:")
for element, result in results_detailed:
    print(f"  {element} -> {result:.2f}")

print("\nОшибки:")
for element, error_msg in errors_detailed:
    print(f"  {element} -> {error_msg}")