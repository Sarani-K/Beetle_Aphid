#!/usr/bin/env python3

import os
import sys
import platform
from pathlib import Path

class LocalSetup:
    def __init__(self):
        home = Path.home().__str__()
        self.src_dir = home + '/Projects/HelloSundance'
        self.trilinos_root_dir = home + '/Code/TTUTrilinos'

        # Find python information
        self.python_prefix = sys.prefix 
        pv = platform.python_version_tuple()
        self.python_version = '{}.{}'.format(pv[0], pv[1])
        self.Python3_ROOT_DIR = '{}/lib/python{}/site-packages/pybind11'.format(
            sys.prefix, self.python_version)

        # Setup for a Mac
        if os.uname().sysname == "Darwin":
            self.ldflags = ""
        else: # Settings for a typical Ubuntu system
            arch = os.uname()[4]
            self.ldflags="-Wl,--no-undefined"


from generic_config import configureCMake

configureCMake( LocalSetup() )
