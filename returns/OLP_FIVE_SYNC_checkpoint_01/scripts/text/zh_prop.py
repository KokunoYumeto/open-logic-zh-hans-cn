# SPDX-License-Identifier: MIT
"""Chinese targeted changes on passages flagged by formula or historic comparisons."""
from edit import *
assert ed=='zh-Hans'
f='content/methods/induction/induction-on-N.tex'
replace('dicebasis',f,(60,61),(49,50),r'''\item \emph{归纳奠基}：先单独考虑 $P(0)$，即没有骰子时点数和为 $0$；再证
  $P(1)$，即只用一个骰子就可以掷出 $1$ 与 $6$ 之间的任何整数；''','The empty throw of erratum 572 remains a separate case. The induction list also needs the accepted one-die claim.')
replace('diceproof',f,(65,68),(54,55),r'''（1）中，没有骰子时唯一的点数和是 $0$，它正是 $0$ 与 $0$ 之间唯一的整数。
观察一个六面骰子，它有六个面，$1$ 到 $6$ 的每个数都出现在其中一面上。因此，只用一个骰子就能掷出 $1$ 与 $6$ 之间的任何整数。''','The old paragraph ends with the empty sum and lacks the proof by inspecting all six faces. This restores that proof after the retained zero case.')
f='content/second-order-logic/sol-and-set-theory/power-of-continuum.tex'
replace('cantor-injection',f,(79,84),(71,76),lines(f,(79,84)),'The translated display tested injectivity only on pairs of codes. The accepted display quantifies over all pairs. The restricted version proposed for the distinct infinitude predicate has no counterpart at this Cantor sentence.','formula with different scope')
f='content/second-order-logic/metatheory/undecidability-and-axiomatizability.tex'
change('arithmetic-appeal',f,(30,31),r'令~$!A$ 为算术语言中的!!a{sentence}。由~$\Th{PA^2}$ 的范畴性，',r'令~$!A$ 为算术语言中的!!a{sentence}。','The accepted implication starts immediately after the choice of the arithmetic sentence. The explicit appeal to categoricity was an added justification, distinct from the proposed changes to quantified variables below.','unrecorded addition')
f='content/computability/computability-theory/complete-ce-sets.tex'
replace('reduction-direction',f,44,(40,46),r'''同样，按照先前把 $K_0$ 归约到 $K_1$ 的办法，也能把 $K_0$ 归约到 $K$。因此 $K$ 也完全。''','The proposed comparison with the earlier reduction and the completeness conclusion remain. The added simulation argument and its display are absent from the proposal.','unrecorded expansion')
f='content/computability/computability-theory/universal-part-function.tex'
change('uniform-definition',f,31,r'f_e(x)\simeq\fn{Un}(e,x)',r'f_e(x)=\fn{Un}(e,x)','The local proposal for partial recursiveness of a coded ternary function leaves this earlier enumeration definition untouched.','unregistered equality change')
f='content/computability/recursive-functions/trees.tex'
replace('subtree-recursion',f,(49,54),(40,45),r'''则 $g_f(s,k)=f((s)_0)\concat\dots\concat f((s)_k)$ 也是
  原始递归的：
    \begin{align*}
      g(s,0) & = f((s)_0)\\
      g(s,k+1) & = g(s,k)\concat f((s)_{k+1})
    \end{align*}''','The proposal concerns levels alone. Restore the accepted inclusive last index, its base element and both occurrences of the unsubscripted function in the display.','unregistered change to a recursion')
finding('recursive-index',f,(49,56),'The last index in the helper is inclusive but the application gives the length. The display also drops the subscript.','Use a count with an empty base, or adjust the last index and specify the empty case. Keep the function name consistent.','not proposed','Neither the level correction in PR 475 nor the parallel erratum alters the recursion. The release follows the accepted definition.')
f='content/computability/recursive-functions/sequences.tex'
change('concatenation-bound',f,(163,164),r'\bmin{v < 1+\fn{sequenceBound}',r'\bmin{v < \fn{sequenceBound}','The proposed search adds a factor test and separates bounded quantifiers. It leaves the strict search bound unchanged.','unregistered change of bound')
f='content/computability/recursive-functions/halting-problem.tex'
replace('conditional-index',f,(73,75),64,'如果 $h$ 是部分递归的，则 $d$ 也是部分递归的。因此，Kleene 范式','The conditional dependence on the assumed partial recursiveness was replaced by an unrequested argument from cases.','altered justification')
replace('halting-branches',f,(78,86),(68,73),r'''\item 若 $h(e_d,e_d)=1$，则 $\cfind{e_d}(e_d)\fdefined$。但
  $\cfind{e_d}\simeq d$，而 $d(e_d)$ 有定义当且仅当
  $h(e_d,e_d)=0$。所以 $h(e_d,e_d)\neq 1$。
\item 若 $h(e_d,e_d)=0$，则 $\cfind{e_d}(e_d)\fundefined$。然而仍有
  $\cfind{e_d}\simeq d$，而 $d(e_d)$ 没有定义当且仅当
  $\cfind{e_d}(e_d)\fdefined$。''','Keep the elimination of the non-index case under erratum 54, restoring both accepted branch conclusions and the definedness test in the second.','altered branch conclusions')
replace('halting-conclusion',f,(88,91),75,r'''由此可见，$e_d$ 毕竟不可能是部分递归函数的指标。但若 $h$ 是部分递归的，$d$ 也将是部分递归的，因而把 $e_d$ 定义为它的一个指标就是允许的。我们只好断定 $h$ 不可能是部分递归的。''','Restore the reasoning from the two contradictory cases through admissibility of the index. Erratum 54 removes only the spurious additional disjunct earlier in the proof.')
f='content/computability/recursive-functions/trees.tex'
change('subtree-syntax',f,(48,49),r'''，则
则 $g_f(s,k)''',r'''，则
  $g_f(s,k)''','The repaired sentence has a single consequent marker at the end of the preceding line.','duplicated connective')
f='content/computability/recursive-functions/halting-problem.tex'
change('diagonal-anchor',f,(86,89),'由此可见，$e_d$ 毕竟不可能是部分递归函数的指标。','由此可见，$e_d$ 终究不可能是部分递归函数的指标。','The restored last paragraph begins at English line 86. This locator includes its entire argument and supersedes the shorter line window in the preceding repair.','context of restored conclusion')
f='content/turing-machines/machines-computations/unary-numbers.tex'
change('doubler-target',f,190,r'\olref[tur][mac][rep]{fig:doubler}',r'\olref[tur][mac][rep]{ex:doubler}','The cited example and figure have separate valid labels. Restore the reference to the example as the English does.','wrong reference target')
f='content/proof-theory/natural-deduction/rules-N1.tex'
replace('eigen-n1',f,(130,131),(130,131),r'''$\Elim{\lexists}$ 中，$a$ 不得出现在前提
或任何未解除假设中。\Log{N1i} 不包含''','The proposed condition in the table for the sequent presentation does not amend the caption for the formula presentation. The accepted restriction is reinstated here.','unregistered alteration of side condition')
finding('eigen-n1',f,(128,131),'The displayed subproof typically starts from a witness instance, so an unrestricted ban on occurrence in open assumptions excludes intended applications.','Exclude the discharged witness assumptions and name the conclusion, major premise and remaining open assumptions.','not proposed for this caption','Erratum 896 addresses a distinct table with different rule statements. This caption retains the accepted wording.')
f='content/proof-theory/normalization/reductions.tex'
replace('false-labels',f,(272,291),(249,270),lines(f,(249,270),base).replace(r'\RightLabel{\FalseInt}'+'\n','\n'),'The juxtaposed diagrams have two extra labels. Neither the disjunction discharge proposal nor the new definition of a cut adds labels to this implication diagram.','two unregistered diagram additions')
f='content/proof-theory/normalization/translations.tex'
replace('N1i-corollary',f,(321,326),(317,323),'','The final corollary keeps both qualified statements and the proposed proof by preservation for the sequent presentation. The additional paragraph arguing separately via the formula presentation occurs in neither accepted nor proposed proof.','unrecorded extra argument')
f='content/proof-theory/natural-deduction/translation-N2i.tex'
replace('classical-target',f,(105,117),(119,120),r'''  !!a{proof}~$\pi_1$。取
  !!{proof}~$\pi$ 为''','The previously introduced uniform succedent convention concerns the implication case. The classical derivation has a specific target.','unregistered convention in classical case')
replace('classical-display',f,(107,117),(121,131),lines(f,(121,131),base).replace(r'\Delta','!A'),'Keep the unlabeled premise specified by the proposal. Restore the explicit result formula in the axiom and both inferences of the classical derivation.','unregistered empty-succedent shortcut')
replace('classical-remainder',f,(115,119),(134,135),r'''  否则用~$!A$ 应用 \RightR{\Weakening}。
''','Keep the separate vacuous-discharge case and remove the extra claim that a different cut convention also proves the nonvacuous case.','extra justification')
if '## Chinese classical target' not in (R/'OPEN_DECISIONS.md').read_text():
 decision('Chinese classical target','The Chinese translation of the classical reductio construction used the conditional succedent convention from the implication case throughout. PR 483 allows the empty succedent convention for implication but prescribes a separate cut in the classical case. I restored the explicit final formula there, retaining the unlabeled sequent premise and vacuous-discharge branch under the recorded proposal. I did not add the proposed extra cut, which the text lacked. See repairs classical-target, classical-display and classical-remainder.')
f='content/first-order-logic/axiomatic-deduction/proving-things.tex'
change('mp-scope',f,19,'这里唯一需要的规则是~MP','唯一的规则是~MP','The old propagation log restricted the claim to the rules needed here. English instead describes the whole system. The recorded proposal concerns the spelling of MP, not that new scope.','unregistered restriction')
