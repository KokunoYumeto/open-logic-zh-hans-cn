# SPDX-License-Identifier: MIT
from edit import *
assert ed=='zh-Hans'
f='content/first-order-logic/syntax-and-semantics/first-order-languages.tex'
change('true-tag',f,104,r'\iftag{defTrue}{\ycomma !!{truth}~$\ltrue$}{}}{}.',r'\iftag{defTrue}{\ycomma !!{truth}~$\ltrue$}{}.}{}','With no defined symbol selected, an extra full stop survived outside the list. Move it inside the enclosing conditional exactly as in the last accepted hunk.','extraneous output in empty branch')
