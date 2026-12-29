from tools import calculator, word_count, current_date

tests = [
    ("calculator 10+20", calculator(10, 20), 30),
    ("calculator 100+23", calculator(100, 23), 123),
    ("word_count", word_count("Anjan is learning AI"), 4),
    ("current_date format", len(current_date()), 10),
]

passed = 0
for name, got, expected in tests:
    ok = got == expected
    passed += ok
    print(name, "PASS" if ok else f"FAIL got {got} expected {expected}")

print(f"Score: {passed}/{len(tests)}")
