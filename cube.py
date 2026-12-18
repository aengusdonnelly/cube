import numpy as np
import random
import copy

class Cube:

    def __init__(self):

        self.state = {
            "U": np.full((3, 3), "w"),
            "D": np.full((3, 3), "y"),
            "F": np.full((3, 3), "g"),
            "B": np.full((3, 3), "b"),
            "R": np.full((3, 3), "r"),
            "L": np.full((3, 3), "o")
        }

        self.solved_state = copy.deepcopy(self.state)

    @property
    def is_solved(self):
        return all(
            np.array_equal(self.state[side], self.solved_state[side])
            for side in self.state
        )

    def turn(self, side, turns):

        for _ in range(turns):

            old_state = copy.deepcopy(self.state)

            self.state[side][0, 0] = old_state[side][2, 0]
            self.state[side][0, 2] = old_state[side][0, 0]
            self.state[side][2, 2] = old_state[side][0, 2]
            self.state[side][2, 0] = old_state[side][2, 2]

            self.state[side][0, 1] = old_state[side][1, 0]
            self.state[side][1, 2] = old_state[side][0, 1]
            self.state[side][2, 1] = old_state[side][1, 2]
            self.state[side][1, 0] = old_state[side][2, 1]

            if side == "U":
                self.state["F"][0, :] = old_state["R"][0, :]
                self.state["R"][0, :] = old_state["B"][0, :]
                self.state["B"][0, :] = old_state["L"][0, :]
                self.state["L"][0, :] = old_state["F"][0, :]

            elif side == "D":
                self.state["F"][2, :] = old_state["L"][2, :]
                self.state["L"][2, :] = old_state["B"][2, :]
                self.state["B"][2, :] = old_state["R"][2, :]
                self.state["R"][2, :] = old_state["F"][2, :]

            elif side == "F":
                self.state["U"][2, :] = np.flip(old_state["L"][:, 2])
                self.state["L"][:, 2] = old_state["D"][0, :]
                self.state["D"][0, :] = np.flip(old_state["R"][:, 0])
                self.state["R"][:, 0] = old_state["U"][2, :]

            elif side == "B":
                self.state["U"][0, :] = old_state["R"][:, 2]
                self.state["R"][:, 2] = np.flip(old_state["D"][2, :])
                self.state["D"][2, :] = old_state["L"][:, 0]
                self.state["L"][:, 0] = np.flip(old_state["U"][0, :])

            elif side == "R":
                self.state["U"][:, 2] = old_state["F"][:, 2]
                self.state["F"][:, 2] = old_state["D"][:, 2]
                self.state["D"][:, 2] = np.flip(old_state["B"][:, 0])
                self.state["B"][:, 0] = np.flip(old_state["U"][:, 2])

            elif side == "L":
                self.state["U"][:, 0] = np.flip(old_state["B"][:, 2])
                self.state["B"][:, 2] = np.flip(old_state["D"][:, 0])
                self.state["D"][:, 0] = old_state["F"][:, 0]
                self.state["F"][:, 0] = old_state["U"][:, 0]

    def scramble(self):

        for i in range(20):

            side = random.choice(["U", "D", "F", "B", "R", "L"])
            turns = random.choice([1, 2, 3])

            print(side, turns)
            self.turn(side, turns)

if __name__ == "__main__":

    cube = Cube()