# SPDX-License-Identifier: MIT
from edit import *
assert ed=='zh-Hans'
d='content/lambda-calculus/'
f=d+'church-rosser/parallel-beta-eta-reduction.tex'
replace('sub-fresh',f,(73,75),(72,74),'  因此，由归纳假设及','The final substitution step invokes the induction hypothesis and the cited eta clause. The additional argument about representatives is outside PR 484 and the witness correction in E473.','extra proof steps')
f=d+'lambda-definability/fixpoints.tex'
change('mult',f,24,r'\lambd[ab][b (\fn{Add}\, a) \num0]',r'\lambd[ab][a (\fn{Add}\, b) \num0]','Swapping the iterator and argument computes the same numerical product but gives a different defining term. Restore the displayed term while retaining the recorded Church zero.','different lambda term')
f=d+'introduction/primitive-recursion.tex'
change('successor',f,29,r"F'(\num{n},\num{\vec m})",r"F'(\num{n+1},\num{\vec m})",'The normalization example specializes the successor equation. Keep the registered distinction between multivariate representative and wrapper, and restore the successor input.','different argument')
f=d+'lambda-definability/truth-values.tex'
change('represents',f,(25,32),'!!{lambda definable}，并称项~$R$ 表示它。','!!{lambda definable}。','The definition ends with the two cases for the relation. Remove a second naming convention introduced only in the translation. The local script letter distinguishes the relation from its realizing term.','extra convention')
f=d+'syntax/unique-readability.tex'
replace('prefix-app',f,(78,81),(63,66),r'''      $(P'Q')$ 的形式。那么~$P$ 是~$P'$ 的真前段，或反之；
      由\olref{lem:initial}，这是不可能的。因此
      $P,Q$ 都由~$M$ 唯一确定。再由归纳假设，$P,Q$ 的构成过程各自唯一。''','The source proceeds from an alternative construction directly to the proper prefix contradiction. Chinese interposed an extra inequality hypothesis and an explicit second-factor equality. Neither appears in the proposal set.','extra proof steps')
