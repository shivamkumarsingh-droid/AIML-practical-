% Timetable facts
timetable(monday, 9, java, rahul, room101).
timetable(monday, 10, python, amit, room102).
timetable(tuesday, 9, ai, priya, room103).
timetable(wednesday, 11, dbms, rahul, room101).

% Faculty query
faculty_subject(Faculty, Subject) :-
    timetable(_, _, Subject, Faculty, _).

% Classroom query
classroom_subject(Room, Subject) :-
    timetable(_, _, Subject, _, Room).

% Day-wise query
day_subject(Day, Subject) :-
    timetable(Day, _, Subject, _, _).
