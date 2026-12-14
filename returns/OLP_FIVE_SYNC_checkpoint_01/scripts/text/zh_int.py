# SPDX-License-Identifier: MIT
from edit import *
assert ed=='zh-Hans'
f='content/counterfactuals/minimal-change-semantics/contraposition.tex'
change('goethe',f,(29,31),lines(f,(28,30),base),lines(f,28,base)+'\n'+lines(f,30,base),'The indexed family for the center and consistent model name are recorded. The two other singleton assignments do not occur in the English or PR 481 or E74.','unrecorded extra formulas')
d='content/intuitionistic-logic/'
f=d+'semantics/topological-semantics.tex'
change('topology',f,(33,35),lines(f,(29,30),base),lines(f,29,base).split('拓扑本身')[0],'The two changes from topology to topological space stay under PR 481. The further restatement of the definition after them is absent from both readings.','extra definition')
d+='soundness-completeness/'
f=d+'lindenbaum.tex'
replace('consistent',f,(110,111),(103,104),r'  首先，$\Gamma^* \Proves/ !A$，所以~$\Gamma^*$ 一致。因此','The consistency step is immediate in the source. The additional derivation from falsity concerns neither the enumeration nor its registered eligibility amendment.','unrecorded proof interpolation')
f=d+'truth-lemma.tex'
replace('negcase',f,30,(30,45),r'    \item \indcase!{!A}{\lnot !B}{}','The starred induction clause has an empty proof argument. The added two-direction proof of the negation case has no corresponding proposal. E440 concerns the introductory sentence.','unrecorded proof interpolation')
f=d+'soundness-axd.tex'
replace('ax-premise',f,(41,42),(39,40),lines(f,39,base)+'\n'+r'    $\Gamma \Entails !A$。','The premise case concludes with the unsubscripted formula. PR 481 changes the prefix range and the induction hypothesis only.','unrecorded formula correction')
finding('ax-premise',f,(40,42),'The last entailment loses the index of the premise.',r'Write \(\Gamma \Entails !A_n\) in this case.','No matching change in PR 481.',r'The assumption concerns \(!A_n\). A premise need not entail some different formula \(!A\).')
f='content/intuitionistic-logic/introduction/bhk-interpretation.tex'
finding('bhk',f,(102,103),'The first occurrence omits the parameter of the curried function.',r'Use \(k_{g,M}\) for both occurrences.','#481','The subsequent evaluation depends on both the construction and the function. The current edition retains the shorter first occurrence.')
for file,en,ln,why in [('formulas',22,19,'The formation rule follows the special atomic clause. The variable arity in the general clause has no explicit lower bound in the accepted text.'),('valuations-sat',28,28,'The valuation recursion states the arity without a strict bound after the nullary case. No registered edit restricts this quantifier.')]:
 f='content/many-valued-logic/syntax-and-semantics/'+file+'.tex'
 change('arity-'+file,f,en,r'元数~$n>0$',r'元数~$n$',why,'unregistered hypothesis')
