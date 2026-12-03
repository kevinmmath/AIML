# AIML

AIML lab programs, installable with pip.

## Install

```
pip install git+https://github.com/kevinmmath/AIML.git
```

## Use

```
aiml list            # list the programs
aiml get             # copy all programs into the current folder
aiml get knn 8       # copy only some (by name, part of a name, or number)
aiml get -o labs     # copy into the folder "labs"
aiml show knn        # print a program
aiml run knn         # run a program
```

## Adding programs

Put new files in `aiml/programs/`, bump `version` in `pyproject.toml`, then commit and push.
Update an install with:

```
pip install --upgrade git+https://github.com/kevinmmath/AIML.git
```
