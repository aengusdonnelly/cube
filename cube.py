import numpy as np

class Cube:

    def __init__(self):

        self.sides = {
            "U": np.full((3, 3), "w"),
            "D": np.full((3, 3), "y"),
            "F": np.full((3, 3), "g"),
            "B": np.full((3, 3), "b"),
            "R": np.full((3, 3), "r"),
            "L": np.full((3, 3), "o")
        }

    def turn(self, side, turns):

        for _ in range(turns):

            old_sides = {
                "U": self.sides["U"].copy(),
                "D": self.sides["D"].copy(),
                "F": self.sides["F"].copy(),
                "B": self.sides["B"].copy(),
                "R": self.sides["R"].copy(),
                "L": self.sides["L"].copy()
            }

            self.sides[side][0, 0] = old_sides[side][2, 0]
            self.sides[side][0, 2] = old_sides[side][0, 0]
            self.sides[side][2, 2] = old_sides[side][0, 2]
            self.sides[side][2, 0] = old_sides[side][2, 2]

            self.sides[side][0, 1] = old_sides[side][1, 0]
            self.sides[side][1, 2] = old_sides[side][0, 1]
            self.sides[side][2, 1] = old_sides[side][1, 2]
            self.sides[side][1, 0] = old_sides[side][2, 1]

            if side == "U":
                self.sides["F"][0, :] = old_sides["R"][0, :]
                self.sides["R"][0, :] = old_sides["B"][0, :]
                self.sides["B"][0, :] = old_sides["L"][0, :]
                self.sides["L"][0, :] = old_sides["F"][0, :]

            elif side == "D":
                self.sides["F"][2, :] = old_sides["L"][2, :]
                self.sides["L"][2, :] = old_sides["B"][2, :]
                self.sides["B"][2, :] = old_sides["R"][2, :]
                self.sides["R"][2, :] = old_sides["F"][2, :]

            elif side == "F":
                self.sides["U"][2, :] = np.flip(old_sides["L"][:, 2])
                self.sides["L"][:, 2] = old_sides["D"][0, :]
                self.sides["D"][0, :] = np.flip(old_sides["R"][:, 0])
                self.sides["R"][:, 0] = old_sides["U"][2, :]

            elif side == "B":
                self.sides["U"][0, :] = old_sides["R"][:, 2]
                self.sides["R"][:, 2] = np.flip(old_sides["D"][2, :])
                self.sides["D"][2, :] = old_sides["L"][:, 0]
                self.sides["L"][:, 0] = np.flip(old_sides["U"][0, :])

            elif side == "R":
                self.sides["U"][:, 2] = old_sides["F"][:, 2]
                self.sides["F"][:, 2] = old_sides["D"][:, 2]
                self.sides["D"][:, 2] = np.flip(old_sides["B"][:, 0])
                self.sides["B"][:, 0] = np.flip(old_sides["U"][:, 2])

            elif side == "L":
                self.sides["U"][:, 0] = np.flip(old_sides["B"][:, 2])
                self.sides["B"][:, 2] = np.flip(old_sides["D"][:, 0])
                self.sides["D"][:, 0] = old_sides["F"][:, 0]
                self.sides["F"][:, 0] = old_sides["U"][:, 0]

if __name__ == "__main__":

    cube = Cube()