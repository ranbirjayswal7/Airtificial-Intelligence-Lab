class VacuumWorld:
    def __init__(self, rooms):
        self.rooms = rooms.copy()
        self.location = "A"

    def perceive(self):
        return self.location, self.rooms[self.location]

    def act(self, action):
        if action == "SUCK":
            self.rooms[self.location] = "CLEAN"
        elif action == "RIGHT" and self.location == "A":
            self.location = "B"
        elif action == "LEFT" and self.location == "B":
            self.location = "A"


def simple_reflex_agent(percept):
    location, status = percept
    if status == "DIRTY":
        return "SUCK"
    if location == "A":
        return "RIGHT"
    return "LEFT"


def run_simulation(initial_rooms):
    world = VacuumWorld(initial_rooms)
    print("Initial environment:", world.rooms)

    for step in range(1, 7):
        if all(status == "CLEAN" for status in world.rooms.values()):
            print("All rooms are clean.")
            break

        percept = world.perceive()
        action = simple_reflex_agent(percept)
        print(f"Step {step}: at {percept[0]}, status={percept[1]}, action={action}")
        world.act(action)

    print("Final environment:", world.rooms)


if __name__ == "__main__":
    run_simulation({"A": "DIRTY", "B": "DIRTY"})
