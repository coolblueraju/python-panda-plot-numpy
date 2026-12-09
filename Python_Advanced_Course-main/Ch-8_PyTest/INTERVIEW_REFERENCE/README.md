# Chapter 8 — PyTest Interview Reference

## Mirrored annotated copies
- `1_Basics/` — basic assertions
- `2_Classes/` — testing instance methods
- `3_CheckErrors/` — `pytest.raises()`
- `4_Parametrized_Testing/` — `@pytest.mark.parametrize`
- `Mocks/` — mocking `requests.get`

Every copied `.py` file includes inline comments describing the test or implementation behavior.

## Concepts
- Test functions begin with `test_`.
- `assert expression` verifies expected behavior.
- `pytest.raises(ExceptionType, match="text")` verifies an expected exception.
- `@pytest.mark.parametrize(...)` runs one test against many input sets.
- Fixtures are dependency providers requested as function parameters.
- Mocking replaces external calls or services so tests remain isolated.
- `mocker.patch("module.attribute")` replaces a dependency for the test.
- `.return_value` sets a mocked function's return object.

## Run
```powershell
pytest Ch-8_PyTest/INTERVIEW_REFERENCE/1_Basics
pytest Ch-8_PyTest/INTERVIEW_REFERENCE/2_Classes
pytest Ch-8_PyTest/INTERVIEW_REFERENCE/3_CheckErrors
pytest Ch-8_PyTest/INTERVIEW_REFERENCE/4_Parametrized_Testing
pytest Ch-8_PyTest/INTERVIEW_REFERENCE/Mocks
```
