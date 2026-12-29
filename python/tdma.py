
"""
Engineering Numerical Methods
-----------------------------
Module: TDMA.py
Method: TriDiagonal Matrix Algorithm (Thomas Algorithm)
Author: Your Name
License: MIT

Description:
    This module solves tridiagonal systems of linear equations
    using the Thomas Algorithm.

    Applications:
    - Heat transfer
    - Fluid mechanics
    - Finite difference methods
    - Convection-diffusion equations

Time complexity: O(n)
Space complexity: O(n)
"""


def tdma(a, b, c, d):
    """
    Solve a tridiagonal system of linear equations.

    Parameters
    ----------
    a : list
        Lower diagonal coefficients (a[0] = 0).

    b : list
        Main diagonal coefficients.

    c : list
        Upper diagonal coefficients (c[-1] = 0).

    d : list
        Right-hand side coefficients.

    Returns
    -------
    x : list
        Solution of the linear system.

    Raises
    ------
    ValueError
        If the input dimensions are invalid or
        a zero pivot is encountered.
    """

    n = len(b)

    # Step 1: Validate input dimensions
    if n == 0 or not (len(a) == len(c) == len(d) == n):
        raise ValueError(
            "All coefficient lists must have the same nonzero length."
        )

    if a[0] != 0 or c[-1] != 0:
        raise ValueError(
            "The first lower and last upper coefficients must be zero."
        )

    # Step 2: Create copies of the input arrays
    # This prevents modification of the original coefficients.
    b = [float(value) for value in b]
    d = [float(value) for value in d]
    c = [float(value) for value in c]

    # Step 3: Forward elimination
    # Eliminate the lower diagonal coefficients.

    for i in range(1, n):

        if b[i - 1] == 0:
            raise ValueError("Zero pivot encountered.")

        # Calculate the elimination multiplier
        m = a[i] / b[i - 1]

        # Update the main diagonal
        b[i] = b[i] - m * c[i - 1]

        # Update the right-hand side
        d[i] = d[i] - m * d[i - 1]

    # Step 4: Backward substitution
    # Create a list to store the unknowns.
    x = [0.0] * n

    if b[-1] == 0:
        raise ValueError("Zero pivot encountered.")

    # Calculate the last unknown
    x[-1] = d[-1] / b[-1]

    # Calculate the remaining unknowns
    # from the last equation to the first.
    for i in range(n - 2, -1, -1):

        x[i] = (d[i] - c[i] * x[i + 1]) / b[i]

    return x


# Example application
if __name__ == "__main__":

    # Lower diagonal
    a = [0, -1, -1, -1]

    # Main diagonal
    b = [4, 4, 4, 4]

    # Upper diagonal
    c = [-1, -1, -1, 0]

    # Right-hand side
    d = [2, 4, 6, 13]

    # Solve the system
    solution = tdma(a, b, c, d)

    # Display the results
    print("TDMA Solution")
    print("-------------")

    for i, value in enumerate(solution, start=1):
        print(f"x{i} = {value:.4f}")
