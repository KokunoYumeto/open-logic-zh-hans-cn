# SPDX-License-Identifier: MIT
from edit import *
assert ed=='zh-Hans'
d='content/proof-theory/'
f=d+'cut-elimination/midsequent.tex'
replace('midfresh',f,(161,166),(151,154),r'''不会破坏~$\pi_2$ 中的特征变元条件，因为~$!A(c)$ 中的常项
都没有在~$\pi_2$ 中用作特征变元。\RightR{\lforall} 的特征变元条件仍然
成立，因为~$c$ 不在
$!B \lif !C$ 中出现。''','The extra subproof remains weakened as specified in 482-36. The source checks eigenvariables in the second proof and absence from the implication. The translation added a regularization premise and two more freshness tests.','additional hypotheses')
f=d+'proof-search/completeness.tex'
change('cterm',f,58,r'\item 若 $c\in C$，则 $\Assign{c}{M}=c$。',r'\item 若 $c\in\Domain{M}$，则 $\Assign{c}{M}=c$。','The membership test in the assignment clause uses the model domain. The constant stock is separately defined before the clause and is not the stated test. E966 concerns arity.','different domain')
replace('caseatom',f,(100,101),(92,95),r'''$!A\in\Xi$，则 $!A\notin\Theta$。因此，由
$\Struct{M}$ 的定义，若
$!A\in\Xi$，则
$\Sat/{M}{!A}$。''','The source concludes from the definition of the structure. A further case division into falsity and predicate atoms was supplied only in the Chinese proof.','extra argument')
replace('termfirst',f,(151,154),(151,153),r'''  在失败分支上，每个项 $t\in\Domain{M}$ 最终都会成为“只含~$C_n$
  中的常项、且尚未用于在右侧归约 $\lexists[x][!B(x)]$ 的第一个项”。
  于是对任意 $t\in\Domain{M}$，对某个~$n$''','The source quotes the first unused term condition. The translation substituted a separate finiteness and enumeration explanation for that condition.','different justification')
f=d+'sequent-calculus/rules-proofs.tex'
change('loose-bound',f,(192,193),r'\Proves[2] !D\land !E\Sequent !D\land !E',r'\Proves[4] !D\land !E\Sequent !D\land !E','The example actually has height two. The English concludes only the weaker bound four, which is also true by its definition of bounded provability. The stronger numerical assertion is not a recorded proposal.','different conclusion')
