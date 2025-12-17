from qiskit_optimization import QuadraticProgram
from qiskit_optimization.converters import QuadraticProgramToQubo
from qiskit_algorithms.optimizers import COBYLA
from qiskit_algorithms import QAOA
from qiskit.primitives import StatevectorSampler
from qiskit_optimization.algorithms import MinimumEigenOptimizer


# Initialize the problem
problem = QuadraticProgram()

# Define Binary Variables (x0, x1)
problem.binary_var('x0')
problem.binary_var('x1')

# Define Objective Function (Minimize or Maximize)
# Example: Minimize 3*x0 + 5*x1 + x0*x1
problem.minimize(linear={"x0": 3, "x1": 5}, quadratic={("x0", "x1"): 1})

# print("problem:\n", problem.prettyprint())

# Add Constraint (Optional)
# Example: x0 + x1 == 1
problem.linear_constraint(
    linear={"x0": 1, "x1": 1},
    sense="==",
    rhs=1,
    name="select_one")

# Convert constraints into penalty terms automatically
converter = QuadraticProgramToQubo()
qubo = converter.convert(problem=problem)

# print(f"Penalty set to: {converter.penalty}")
# print("qubo:\n", qubo.prettyprint())

# Setup the classical optimizer (COBYLA is robust for QAOA)
optimizer = COBYLA(maxiter=100)
qaoa = QAOA(
    sampler=StatevectorSampler(),
    optimizer=optimizer,
    reps=1
)

# Create the optimizer linking QAOA to the "problem"
eigen_optimizer = MinimumEigenOptimizer(qaoa)

# Solve the original problem
result = eigen_optimizer.solve(problem)
print(f"Optimal Result: {result.x}")
print(f"Optimal Value: {result.fval}")
