# Python Advanced Course — Interview Reference Map

A separate annotated reference exists inside every chapter. Original source files were not modified.

| Chapter | Reference folder |
|---|---|
| 1 OOP | `Ch-1_OOP/INTERVIEW_REFERENCE/` |
| 2 Inheritance | `Ch-2_Inheritance/INTERVIEW_REFERENCE/` |
| 3 Polymorphism & Decorators | `Ch-3_Polymorphism&Decorators/INTERVIEW_REFERENCE/` |
| 4 Multi-Threading | `Ch-4_Multi-Threading/INTERVIEW_REFERENCE/` |
| 5 Pydantic | `Ch-5_Pydantic/INTERVIEW_REFERENCE/` |
| 6 Async | `Ch-6_Async/INTERVIEW_REFERENCE/` |
| 7 APIs | `Ch-7_APIs/INTERVIEW_REFERENCE/` |
| 8 PyTest | `Ch-8_PyTest/INTERVIEW_REFERENCE/` |
| 9 OS | `Ch-9_OS/INTERVIEW_REFERENCE/` |

## Review order
1. OOP and inheritance
2. Polymorphism and decorators
3. Threading and async concurrency
4. Pydantic and APIs
5. PyTest and OS automation

## Run all standalone reference Python examples
```powershell
Get-ChildItem -Recurse Ch-* -Directory | Where-Object Name -eq INTERVIEW_REFERENCE |
ForEach-Object { Get-ChildItem $_.FullName -Filter '*.py' -File -ErrorAction SilentlyContinue |
ForEach-Object { python $_.FullName } }
```
