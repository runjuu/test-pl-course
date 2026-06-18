import numpy as np
import prairielearn as pl


def generate(data):
    data["correct_answers"]["M"] = pl.to_json(np.array([[1, 2], [3, 4]]))
