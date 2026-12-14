# SPDX-License-Identifier: MIT
from edit import *
f='content/proof-theory/normalization/reductions.tex'
v=lines(f,(249,270),work)
change('proof-paragraph',f,(272,291),v,v.replace('\n\n','\n%\n'),'Two labels removed from a proof left paragraph breaks inside a display. Use comment lines to keep the exact source coordinates without a paragraph token or printed addition.','compile exception')
