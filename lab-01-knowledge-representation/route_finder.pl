road(kathmandu, dhulikhel, 30).
road(dhulikhel, banepa, 10).
road(kathmandu, naubise, 25).
road(naubise, mugling, 75).
road(mugling, pokhara, 95).
road(banepa, sindhuli, 105).
road(sindhuli, mugling, 115).
road(pokhara, baglung, 70).
road(mugling, chitwan, 55).
road(chitwan, hetauda, 60).

connected(A, B, Distance) :- road(A, B, Distance).
connected(A, B, Distance) :- road(B, A, Distance).

route(Start, Goal, Path, Distance) :-
    Start \= Goal,
    travel(Start, Goal, [Start], ReversePath, 0, Distance),
    reverse(ReversePath, Path).

travel(Goal, Goal, Visited, Visited, Distance, Distance).
travel(Current, Goal, Visited, Path, DistanceSoFar, TotalDistance) :-
    connected(Current, Next, LegDistance),
    \+ member(Next, Visited),
    NewDistance is DistanceSoFar + LegDistance,
    travel(Next, Goal, [Next|Visited], Path, NewDistance, TotalDistance).
