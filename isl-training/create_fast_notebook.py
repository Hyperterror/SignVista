#!/usr/bin/env python3
"""
Script to create the fast training notebook (07_fast_training_6hour.ipynb)
Run this to generate the notebook file.
"""

import json

notebook = {
    "cells": [],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.10.0"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 2
}

# Add cells
cells = [
    # Title
    {
        "cell_type": "markdown",
        "metadata": {},
        "source": [
            "# Fast ISL Training - Complete in Under 6 Hours\\n",
            "\\n",
            "This notebook is optimized for speed while maintaining good accuracy:\\n",
            "- **Smart sampling** - Uses subset of data for faster training\\n",
            "- **Parallel loading** - Loads data faster\\n",
            "- **Efficient models** - Smaller but accurate architectures\\n",
            "- **Early stopping** - Stops when accuracy plateaus\\n",
            "\\n",
            "**Expected time:** 4-5 hours total\\n",
            "- Data loading: 30-45 minutes\\n",
            "- Image model training: 1-1.5 hours\\n",
            "- Video model training: 2-2.5 hours\\n",
            "\\n",
            "Dataset: `drblack00/isl-csltr-indian-sign-language-dataset`"
        ]
    },
