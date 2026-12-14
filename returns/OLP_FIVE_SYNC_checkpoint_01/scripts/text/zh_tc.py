# SPDX-License-Identifier: MIT
from edit import *
assert ed=='zh-Hans'
def f(part,n):return 'content/incompleteness/'+part+'/'+n+'.tex'
change('tc-term',f('arithmetization-syntax','coding-terms'),(84,86),'如果~$x$ 是某个项的哥德尔数，那么该项\n选择一条','如果~$x$ 是某个项~$s$ 的哥德尔数，那么可为该项\n选择一条','The opening condition lost the name of the term and the construction by which a sequence can be selected for it. The next line uses that name.','missing or incomplete translation',72)

f_rosser=f('incompleteness-provability','rosser-thm')
change('tc-rosser',f_rosser,(109,112),lines(f_rosser,(127,132),base),r"""$\eq/[x][\num n]$。我们还有
$\lnot(\eq[x][\num 0]\lor
\eq[x][\num 1]\lor
\dots\lor
\eq[x][\num{n-1}])$；由
\olref[req][min]{lem:less-nsucc}得到（b）$\lnot(x<\num n)$。""",'The extra zero branch and reference to a different lemma occur in neither the English disjunction argument nor the recorded Rosser proposals. Both branches are replaced by the sole argument present in the accepted text.','unrecorded change',127)

rep='representability-in-q'
mn=f(rep,'minimization-representable')
change('tc-min',mn,215,lines(mn,(211,212),base),r"""\intertext{若~$f(n)=m$，则对每个~$k<m$ 都有
  $g(k,n)\neq 0$。所以}""",'The accepted step states the nonzero value directly. The local auxiliary variable, uniqueness explanation and extra reference have no corresponding proposal.','unrecorded change',211)
rc=f(rep,'representable-comp')
change('tc-standard',rc,(41,42),r'\olref[mod][mar][stm]{prop:thq-standard}',r'\olref[int][def]{def:standard-model}','The named definition is available at the original address. The alternative reference to another chapter belongs to a different argument.','unrecorded change',41)
sg=f(rep,'sigma1-completeness')
change('tc-neq',sg,(119,121),lines(sg,(109,111),base),r"""$\Th{Q}\Proves\eq[t_1][t_2]$。若~$n\neq m$，则
$\Th{Q}\Proves\eq/[\num n][\num m]$；再由
相等的传递性，""",'The numeral inequality has no cross-reference in this argument. Restore the stated second appeal to transitivity and remove the additional attribution.','unrecorded change',109)
change('tc-add',sg,(127,133),lines(sg,(118,120),base),r"""设~$\Sat{N}{t_1<t_2}$。则存在~$k\in\Nat$ 使~$n+k+1=m$。由\olref{lem:q-proves-clterm-id}，$\Th{Q}\Proves\eq[t_1][\num n]$ 且 $\Th{Q}\Proves\eq[t_2][\num m]$。
由本引理第一部分，$\Th{Q}\Proves\eq[{\num k}' + \num n][\num m]$。由相等的传递性可得
$\Th{Q}\Proves\eq[{\num k}'+t_1][t_2]$。所以""",'Restore the omitted evaluations of both closed terms, their lemma reference and the intervening numeral equality used in the transitivity step. The successor stays on the left under 476-60 and E390.','omitted passage',118)

nsa='content/model-theory/basics/nonstandard-arithmetic.tex'
change('tc-half',nsa,(143,146),lines(nsa,(128,130),base),r"""  $x$ 非标准。此外，$x$ 与~$y$ 属于不同区块，
  即 $x \not\approx y$。
  为此，反设二者属于同一区块，即""",'The separate nonzero argument inserted between nonstandardness and the block comparison is absent from the accepted proof and its recorded existential correction.','unrecorded change',128)
mpa='content/model-theory/models-of-arithmetic/models-of-pa.tex'
change('tc-quant',mpa,(179,180),r"$\lforall[x][\lforall[y][(y \neq \Obj{0} \lif x < (x+y))]]$",r"$\lforall[x][(y \neq \Obj{0} \lif x < (x+y))]$",'The accepted proof uses the fixed nonstandard parameter in this formula. The second quantifier was an unrecorded change to its scope.','formula mismatch',173)

ordt='content/set-theory/ordinals/ordtype.tex'
change('tc-orderstatement',ordt,(58,61),lines(ordt,(51,56),base),r"""\begin{align*}
    \ordtype{A, <} = \ordtype{B, \lessdot}&\text{ 当且仅当 }
      \ordeq{\tuple{A, <}}{\tuple{B, \lessdot}}\\
    \ordtype{A, <} \in \ordtype{B, \lessdot}&\text{ 当且仅当 }
      \ordeq{\tuple{A, <}}{\tuple{B_b, \lessdot_b}}\text{ 对某个 }b \in B
\end{align*}""",'The proof display for 479-32 had displaced both clauses of the corollary. Restore the order-type equality and membership statements with their original arguments.','missing or incomplete translation',51)
change('tc-orderproof',ordt,(69,76),lines(ordt,(63,67),base),lines(ordt,(51,56),base).replace('\\text{ 当且仅当对某个 $b\\in B$，}\n  \\ordeq{\\alpha}',r'\text{ 当且仅当对某个 $b\in B$，}\ordeq{\alpha}'),'Keep the already translated 479-32 equivalences in their proper location directly before the two directions of the proof that refer to them.','misplaced passage',63)
rf='content/set-theory/replacement/refproofs.tex'
change('tc-reflect-list',rf,(58,61),lines(rf,(57,59),base),r"""\land$（因为这三个联结词在表达上已经充分）。令 $\psi_1,\ldots,\psi_k$
依复杂度枚举 $\phi$ 的所有子公式，使得
$\psi_k=\phi$。由""",'The accepted proof enumerates all subformulas in complexity order with the original formula last. The local list of existential matrices alone omitted that condition.','missing or incomplete translation',57)
change('tc-reflect-ind',rf,(68,75),lines(rf,(66,73),base),r"""我们对 $\psi_i$ 的复杂度作归纳，证明对任意 $\overline{a}_i\in V_\beta$，
都有
$\psi_i(\overline{a}_i)\leftrightarrow
\psi_i^{V_\beta}(\overline{a}_i)$。若 $\psi_i$ 是原子公式，结论显然成立。
这个双条件还表明，若 $\psi_i$ 是满足该性质的子公式之否定或合取，
则 $\psi_i$ 本身也满足该性质。因此，唯一需要
处理的情形是量化。固定
$\overline{a}_i\in V_\beta$，则：""",'The induction must refer to the same indexed list as the witness property. The alternative matrix enumeration had introduced a separate variable and a different quantifier case.','unrecorded change',66)
change('tc-reflect-end',rf,88,lines(rf,86,base),r'归纳至此完成；由 $\psi_k=\phi$ 即得结论。','The last equality is supplied by the ordering of the subformulas, as stated in the accepted final line.','formula mismatch',86)

segment='content/set-theory/card-arithmetic/simp.tex'
change('tc-segment-product',segment,(87,88),lines(segment,(84,85),base),lines(segment,(84,85),base).replace(r'\times',r'\ordtimes '),'The segment estimate substituted Cartesian products for the two ordinal products in the source. Their sizes agree but the displayed operations differ. E1094 concerns only the following finite case.','formula mismatch',84)

change('tc-reflect-open',rf,59,r'\land$（因为这三个联结词',r'$\land$（因为这三个联结词','Restore the opening math delimiter before conjunction omitted in the preceding subformula-list repair.','formula mismatch',57)

lk=f('arithmetization-syntax','proofs-in-lk')
change('tc-initial',lk,(79,80),'单节点!!{derivation}的哥德尔数为','初始相继式的哥德尔数为','The unsponsored replacement described a one-node derivation where the accepted sentence describes the initial sequent. Restore the named object and preserve the displayed code.','changed mathematical object',72)
finding('tc-initial',lk,(79,80),'The prose calls the paired leaf code the number of the initial sequent.','Describe the pair as the number of the derivation consisting of that initial sequent.','No corresponding change in the supplied proposals.','The first component is the arity marker for a leaf, and the second already holds the sequent code.')

