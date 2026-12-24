% Student marks
marks(rahul, 95).
marks(amit, 65).
marks(rohan, 30).
marks(saurabh, 82).

% Classification rules
topper(X) :-
    marks(X, M),
    M >= 85.

average(X) :-
    marks(X, M),
    M >= 40,
    M < 85.

fail(X) :-
    marks(X, M),
    M < 40.
