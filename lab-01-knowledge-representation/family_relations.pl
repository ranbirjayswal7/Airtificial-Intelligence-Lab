parent(alex, jordan).
parent(alex, riley).
parent(taylor, jordan).
parent(taylor, riley).
parent(jordan, sam).
parent(casey, sam).
parent(riley, morgan).
parent(devon, morgan).

male(alex).
male(jordan).
male(sam).
male(devon).

female(taylor).
female(riley).
female(casey).
female(morgan).

father(Father, Child) :-
    parent(Father, Child),
    male(Father).

mother(Mother, Child) :-
    parent(Mother, Child),
    female(Mother).

child(Child, Parent) :-
    parent(Parent, Child).

sibling(PersonA, PersonB) :-
    parent(Parent, PersonA),
    parent(Parent, PersonB),
    PersonA \= PersonB.

grandparent(Grandparent, Grandchild) :-
    parent(Grandparent, Parent),
    parent(Parent, Grandchild).

grandchild(Grandchild, Grandparent) :-
    grandparent(Grandparent, Grandchild).

ancestor(Ancestor, Descendant) :-
    parent(Ancestor, Descendant).
ancestor(Ancestor, Descendant) :-
    parent(Ancestor, Intermediate),
    ancestor(Intermediate, Descendant).
