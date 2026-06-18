import prairielearn as pl
import sympy


def generate(data):
    x, y = sympy.symbols("x y")
    data["correct_answers"]["expr"] = pl.to_json(x**2 + y**2)
