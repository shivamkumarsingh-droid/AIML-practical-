% Facts
student(rahul).
student(amit).
student(saurabh).

course(java).
course(python).

% Relationships
enrolled(rahul, java).
enrolled(amit, python).
enrolled(saurabh, java).

% Rules
studies(X, Y) :-
    enrolled(X, Y).

% Queries
% ?- student(rahul).
% ?- enrolled(saurabh, java).
% ?- studies(amit, python).
