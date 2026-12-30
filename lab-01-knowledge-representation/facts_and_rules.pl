student(maya).
student(arin).
student(noah).

completed(maya, programming).
completed(maya, mathematics).
completed(arin, programming).
completed(noah, mathematics).

course(ai_fundamentals).
prerequisite(ai_fundamentals, programming).
prerequisite(ai_fundamentals, mathematics).

eligible_for_ai_course(Student) :-
    student(Student),
    completed(Student, programming),
    completed(Student, mathematics).

missing_prerequisite(Student, Course, Required) :-
    student(Student),
    course(Course),
    prerequisite(Course, Required),
    \+ completed(Student, Required).
