curl https://downloads.python.org/pypy/pypy3.10-v7.3.15-linux64.tar.bz2 -o pypy3.10-v7.3.15-linux64.tar.bz2
tar xf pypy3.10-v7.3.15-linux64.tar.bz2
rm pypy3.10-v7.3.15-linux64.tar.bz2
./pypy3.10-v7.3.15-linux64/bin/pypy3 -m ensurepip
./pypy3.10-v7.3.15-linux64/bin/pypy3 -m pip install -U pip wheel
./pypy3.10-v7.3.15-linux64/bin/pypy3 -m pip install xlsxwriter
./pypy3.10-v7.3.15-linux64/bin/pypy3 -m pip install networkx
./pypy3.10-v7.3.15-linux64/bin/pypy3 -m pip install matplotlib