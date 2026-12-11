import os, pathlib
from matplotlib import pyplot

from .src.inset import *
from .src.adjust_plots import *
from .src.colors import *
from .src.legend import *
from .src.export import *
from .src.annotations import *
from .src.figure import *
from .src.pie import *
from .src.violin import *
from .src.line import plot
from .src.bar import bar
from .src.scatter import scatter
from .src.time_freq import time_freq, time_freq_signal
from .src.morphologies import nrnvyz
from .src.surface import twoD_plot, matrix
from .src.images import image, load_image

def set_style(label='manuscript'):
    """
    set the matplotlib style sheet
    """
    if label in ['manuscript', 'default']:
        pyplot.style.use(os.path.join(pathlib.Path(__file__).resolve().parent,
                                    'style-sheets', 'manuscript.py'))
    elif label in ['dark-notebook']:
        pyplot.style.use(os.path.join(pathlib.Path(__file__).resolve().parent,
                                    'style-sheets', 'dark-notebook.py'))
    elif label in ['dark']:
        pyplot.style.use(os.path.join(pathlib.Path(__file__).resolve().parent,
                                    'style-sheets', 'dark.py'))
    elif label in ['slides-light', 'slides-dark']:
        # matched to the 16:9 Quarto talk template (full slide frame)
        pylab.style.use(os.path.join(pathlib.Path(__file__).resolve().parent,
                                    'style-sheets', label+'.py'))
    else:
        pyplot.style.use(os.path.join(pathlib.Path(__file__).resolve().parent,
                                    'style-sheets', 'manuscript.py'))

set_style('default')


