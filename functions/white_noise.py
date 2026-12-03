import numpy as np
<<<<<<< HEAD

def white_noise(
    seed = False,
    n: int = 10,
    var: int = 10
):
    """
    Generates white noise.

    args:
        n: Number of time points.
        var: Variance.
        seed: Seed for repoductible experiments.
    """

    time = np.arange(n)

    if seed is not False:
        np.random.seed(seed)
        
    values = np.random.randn(n) * var

=======
import plotly.express as px

def white_noise(
    n = 10,
    var = 10,
    seed = False
):
    """
    Generate white noise.

    args:
        n: number of time points.
        var: The variance
        seed: Seed for reproducible experiments. Default is false.

    """
    time = np.arange(n)
    
    if seed is False:
        values = np.random.randn(n) * var 
    else:
        np.random.seed(seed)
        values = np.random.randn(n) * var
        
>>>>>>> eb2690753244eb72933201c7d48245b71e646c7b
    return time, values