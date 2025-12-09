How is pass-by-object-reference different from pass-by-value?
How is it different from pass-by-reference?
Why does Python's approach make sense for its design goals?
What are potential pitfalls for programmers coming from Java or C++?

In python pass-by-object-reference is different from call-by-calue in that instead of reviving a copied value, the function gets acess tot he actual object itself, meaning if you make changes to a mutable object like a list, those changes cary on outside the function. This contrasts with cal-by-refrence mechanism, assigning a parameter to a enw value creates a local binding only and leave the orignal varible alone. this aproach makes sense because it mixed effiency with saftey, it avoids having to copy large data sets over and over while protecting local variables. C++ and java programers might have trouble with behavior.
