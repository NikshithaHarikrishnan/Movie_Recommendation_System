import sys

# Disable _wmi to prevent platform.py from hanging on WMI queries
sys.modules['_wmi'] = None

import streamlit.web.cli as stcli

if __name__ == '__main__':
    sys.argv = ["streamlit", "run", "app/main.py"]
    sys.exit(stcli.main())
