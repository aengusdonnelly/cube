import numpy as np
import random
import copy

class Cube:
    """
    Represents a standard 3x3 Rubik's Cube.

    The cube is represented using a dictionary containing six NumPy
    arrays, one for each face. Each array is a 3x3 matrix representing
    the colours of the stickers on that face.

    Face notation:
        U: Up    (white)
        D: Down  (yellow)
        F: Front (green)
        B: Back  (blue)
        R: Right (red)
        L: Left  (orange)

    Attributes:
        state (dict[str, np.ndarray]):
            The current state of the cube. Each key represents a face,
            and its corresponding value is a 3x3 NumPy array containing
            the colours of that face.

        solved_state (dict[str, np.ndarray]):
            A deep copy of the original solved configuration.
            Used to determine whether the cube has returned to its
            solved state.

    Example:
        >>> cube = Cube()
        >>> print(cube.is_solved)
        True

        >>> cube.turn("U", 1)
        >>> print(cube.is_solved)
        False
    """

    def __init__(self):
        """
        Initialises a new Rubik's Cube in its solved configuration.

        Creates six 3x3 NumPy arrays, one for each face. Each array
        is initially filled with a single character representing
        the colour of that face.

        A deep copy of the initial state is stored in solved_state
        so that future modifications to state do not affect it.

        Example:
            >>> cube = Cube()
            >>> print(cube.state["U"])
            [['w' 'w' 'w']
             ['w' 'w' 'w']
             ['w' 'w' 'w']]
        """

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
        """
        Checks whether the cube is currently in its solved state.

        Compares every face of the current cube configuration with
        its corresponding face in solved_state using np.array_equal().

        Returns:
            bool: True if every face matches the original solved
                  configuration, otherwise False.

        Example:
            >>> cube = Cube()
            >>> print(cube.is_solved)
            True

            >>> cube.turn("R", 1)
            >>> print(cube.is_solved)
            False
        """
        return all(
            np.array_equal(self.state[side], self.solved_state[side])
            for side in self.state
        )

    def turn(self, side, turns):
        """
        Rotates a specified face of the Rubik's Cube.

        Performs clockwise quarter-turn rotations of the selected
        face, updating both the face itself and the adjacent rows
        or columns on neighbouring faces.

        The cube uses standard face notation:
            U: Up
            D: Down
            F: Front
            B: Back
            R: Right
            L: Left

        Args:
            side (str):
                The face to rotate. Must be one of:
                "U", "D", "F", "B", "R", "L".

            turns (int):
                Number of clockwise quarter-turns to perform.

                1: 90-degree clockwise rotation.
                2: 180-degree rotation.
                3: 270-degree clockwise rotation.

        Internal Variables:
            old_state (dict[str, np.ndarray]):
                A deep copy of the cube's configuration before
                the current rotation. Ensures that all sticker
                movements use the original positions rather than
                values that have already been overwritten.

        Returns:
            None: Modifies self.state directly.

        Example:
            >>> cube = Cube()

            Rotate the upper face clockwise by 90 degrees.
            >>> cube.turn("U", 1)

            Rotate the right face clockwise by 180 degrees.
            >>> cube.turn("R", 2)

            Rotate the front face clockwise by 270 degrees.
            >>> cube.turn("F", 3)
        """

        if side not in ["U", "D", "F", "B", "R", "L"]:
            raise ValueError("Invalid side identifier (Must be 'U', 'D', 'F', 'B', 'R' or 'L')")
        if turns not in [1, 2, 3]:
            raise ValueError("Invalid number of turns (Must be 1, 2 or 3)")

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
        """
        Randomly scrambles the Rubik's Cube using 100 random moves.

        For each move, randomly selects:
            - A face from U, D, F, B, R or L.
            - A rotation count of 1, 2 or 3 quarter-turns.

        The scramble modifies self.state directly.

        Returns:
            None: Modifies self.state directly.

        Example:
            >>> cube = Cube()
            >>> cube.scramble()
            >>> print(cube.is_solved)
            False
        """

        for i in range(100):

            side = random.choice(["U", "D", "F", "B", "R", "L"])
            turns = random.choice([1, 2, 3])

            self.turn(side, turns)

    def restore(self):
        """
        Restores the Rubik's Cube to its original solved configuration.

        Replaces the current cube state with a deep copy of solved_state.
        Using deepcopy ensures that subsequent modifications to the
        current state do not affect the stored solved configuration.

        Returns:
            None: Modifies self.state directly.

        Example:
            >>> cube = Cube()
            >>> cube.scramble()
            >>> cube.restore()
            >>> print(cube.is_solved)
            True
        """

        self.state = copy.deepcopy(self.solved_state)

if __name__ == "__main__":

    cube = Cube()
    cube.scramble()
    cube.restore()