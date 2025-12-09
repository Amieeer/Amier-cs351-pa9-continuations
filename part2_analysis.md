Compare the OBJ language class hierarchy to Python's duck typing.
Identify situations where duck typing is more flexible.
Identify situations where static typing catches more errors.

In OBJ for a function to accept different types of objects, they usually must share a common extends ancestor or implement the exact same method names dynamically. In Python's duck typing, no inheritance relationship is required; objects just need to implement the required methods (`write`, `read`). Duck typing allows for "ad-hoc" polymorphism. I can pass a `MockObject` to `process_file` without those classes needing to inherit from a specific `File` class. Static typing using `Protocol` (structural subtyping) catches missing methods at analysis time rather than runtime.
