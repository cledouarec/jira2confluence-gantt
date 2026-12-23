# Copyright 2021 Christophe Le Douarec
"""Entry point for ``python -m jira2confluencegantt``."""

import sys

from jira2confluencegantt.cli import main

if __name__ == "__main__":
    sys.exit(main())
