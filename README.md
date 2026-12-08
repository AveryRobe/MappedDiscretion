# MappedDiscretion: Chaos in Discrete Maps
MATH300 Project 2 and Final Project: Discrete Maps
Numerical exploration of trajectories, parameter dependence, and chaos in three discrete dynamical systems: Logistic 1D, Tent 1D, and Henon 2D

## Structure for the Project:
-'src/iterator.py' - General map iteration engine that supports 1D and 2D discrete maps
-'src/maps.py' - Implementations of the logistic, tent, and henon maps
-'src/plots.py' - Plotting routines for time series, time delay embeddings, and 2D phase portraits
-'tests/test_maps.py' - Validation tests checking map implementations against analytical fixed points and exact trajectories
'figures/' - Output figures generated for Project 2 anf final poster
-'main.py' - Main point to reproduce the figures and numerical experiments

## Installation & Running: 
'''bash
git clone [https://github.com/AveryRobe/MappedDiscretion.git](https://github.com/AveryRobe/MappedDiscretion.git) cd MappedDiscretion