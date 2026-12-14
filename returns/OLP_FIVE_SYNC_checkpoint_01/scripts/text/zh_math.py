# SPDX-License-Identifier: MIT
from edit import *
assert ed=='zh-Hans'
f='content/sets-functions-relations/arithmetization/cauchy.tex'
for n,en,zh,t in [(1,162,(132,133),'the theorem'),(2,170,141,'its associated exercise')]:
 replace('math-cauchy-'+str(n),f,en,zh,lines(f,zh,base).replace('柯西序列的等价类',r'柯西序列在 $\Realequiv$ 下的等价类'),'The equivalence relation was implicit in '+t+'. Restore its explicit symbol at the point where classes are formed.')
f='content/sets-functions-relations/infinite/card-sb.tex'
replace('math-card-sb',f,(80,81),(73,78),r'还须证明 $\ran{g} = B$。固定 $x \in B \subseteq C$。若 $x \notin F$，则 $g(x) = x$。若','Remove the additional paragraph proving the first inclusion. The source proceeds immediately to a point of the middle set and neither the closure correction nor the cardinality correction supplies that paragraph.','unrecorded departure')
f='content/first-order-logic/axiomatic-deduction/provability.tex'
for label,a,b,k in [('left disjunction',101,125,'Or'),('right disjunction',105,129,'Or'),('left conjunction',118,142,'And'),('right conjunction',131,156,'And'),('modus ponens',134,159,'If'),('the conditional',147,174,'If')]:
 before=lines(f,(b-1,b),base)
 assert '\\tagitem{def'+k+'}{}{' in lines(f,a)
 replace('math-gate-'+str(a),f,(a-1,a),(b-1,b),before.replace('prv'+k,'def'+k),'The empty first arm caused the proof item for '+label+' to disappear when the connective was primitive. Restore the source selection for that item.','unrecorded departure')
f='content/normal-modal-logic/axioms-systems/proofs-in-K.tex'
replace('math-scope',f,(73,74),(72,73),lines(f,(73,74)),'The second and third lines of step six lacked the matching outer parentheses identifying the consequent used in step seven.','incomplete formula')
f='content/normal-modal-logic/completeness/introduction.tex'
replace('math-premise',f,(44,45),35,lines(f,35,base).replace(r'$\Proves/',r'$\Sigma\Proves/'),'The recalled equivalence dropped the premise on the left of the first provability sign. Restore it even though the system also appears as a parameter.','incomplete formula')
f='content/normal-modal-logic/filtrations/euclidean-filtrations.tex'
replace('math-trans-box',f,(114,115),(113,114),lines(f,(113,114),base).replace(r' $\Box!A\in\Gamma$ 且',''),'The box case introduced membership as an additional assumption before the satisfaction premise. The source appeals to modal closure within the proof.','unrecorded departure')
replace('math-trans-diamond',f,(118,122),(119,121),lines(f,(119,121),base).replace(r' $\Diamond!A\in\Gamma$ 且','').replace(r'。由 $C_1(v,w)$，',r'。由模态封闭性，$\Diamond !A \in \Gamma$，故由 $C_1(v,w)$，'),'The diamond case made membership a premise instead of deriving it from modal closure. Restore that reason at the inference where it is used.','unrecorded departure')
f='content/normal-modal-logic/completeness/frame-completeness.tex'
replace('math-conclusion',f,(220,224),(214,217),lines(f,214,base),'The English stops after deriving membership of the negated conjunction. A separate argument for the positive conjunction had been appended without a corresponding proposal.','unrecorded departure')
f='content/normal-modal-logic/syntax-and-semantics/truth-in-model.tex'
replace('math-variables',f,(72,74),(73,74),lines(f,73,base).split('以下各项')[0],'The language already has exactly three atoms in the opening sentence. Remove the additional instruction restricting the exercise letter to those atoms, which has no English counterpart.','unrecorded departure')
