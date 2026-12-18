import sys
from function import hello

if len(sys.argv) == 2:
    hello(sys.argv[1])