# SPDX-License-Identifier: MIT
from edit import *
assert ed=='zh-Hans'
f='content/set-theory/replacement/limofsize.tex'
change('limit',f,(17,23),r'''映射
$x\mapsto\tau(x)$ 把 $A$ 满射到 $\funimage{\tau}{A}$（特别地，若 $A$
可良序化（well-orderable），则 $\cardle{\funimage{\tau}{A}}{A}$）。''',r'''于是 $\tau$ 给出从 $A$ 到
$\funimage{\tau}{A}$ 的满射。\footnote{在良序原则成立的条件下，由此可得
$\cardle{\funimage{\tau}{A}}{A}$。}''','The parenthesis assumed a well-order of the particular domain. The new footnote states the Well-Ordering principle and derives the bound from the surjection.','changed hypothesis and missing footnote')
f='content/set-theory/card-arithmetic/opps.tex'
new=r'''\begin{prop}\ollabel{cardopsmonotone}
设 $\cardfont{a}, \cardfont{b}, \cardfont{c}$ 为基数。
\begin{enumerate}
	\item\ollabel{cardopsmonotone1} 若 $\cardfont{b} \leq \cardfont{c}$，
	则 $\cardfont{a} \cardplus \cardfont{b} \leq \cardfont{a}
	\cardplus \cardfont{c}$ 且 $\cardfont{a} \cardtimes \cardfont{b}
	\leq \cardfont{a} \cardtimes \cardfont{c}$。
	\item\ollabel{cardopsmonotone2} 若 $2 \leq \cardfont{b} \leq
	\cardfont{a}$，则 $\cardfont{a} \cardplus \cardfont{b} \leq
	\cardfont{a} \cardtimes \cardfont{b}$。
\end{enumerate}
\end{prop}

\begin{proof}
对于 \olref{cardopsmonotone1}，假设 $\cardfont{b} \leq
\cardfont{c}$。由于基数是序数，$\cardfont{b} \subseteq
\cardfont{c}$，所以 $\cardfont{a} \disjointsum \cardfont{b}
\subseteq \cardfont{a} \disjointsum \cardfont{c}$ 且 $\cardfont{a}
\times \cardfont{b} \subseteq \cardfont{a} \times \cardfont{c}$。由
\olref[cardinals][cardsasords]{lem:CardinalsBehaveRight} 即得结论。

对于 \olref{cardopsmonotone2}，假设 $2 \leq \cardfont{b} \leq
\cardfont{a}$。由 \olref{cardopsmonotone1}，$\cardfont{a} \cardplus
\cardfont{b} \leq \cardfont{a} \cardplus \cardfont{a}$。由于
$2 = \{0, 1\}$，有 $\cardfont{a} \disjointsum \cardfont{a} =
\cardfont{a} \times 2$，所以 $\cardfont{a} \cardplus \cardfont{a} =
\cardfont{a} \cardtimes 2$。最后，再由 \olref{cardopsmonotone1} 得
$\cardfont{a} \cardtimes 2 \leq \cardfont{a} \cardtimes \cardfont{b}$。
\end{proof}'''
anchor=lines(f,(59,60),base)
change('monotone',f,(64,93),anchor,new+'\n\n'+anchor,'The associativity exercise went straight to the infinite-set criterion. Insert both labeled monotonicity claims and the arguments by inclusion and disjoint sum at that boundary.')
f='content/set-theory/card-arithmetic/simp.tex'
replace('maximum',f,(103,104),106,r'若 $\cardfont{a}, \cardfont{b}$ 是非零基数，且其中至少有一个是无限的，则：','The former statement excluded a finite second factor. Both factors must be nonzero and at least one infinite.')
change('product',f,(113,124),lines(f,(116,121),base),r'''$\cardfont{a}=\max(\cardfont{a},\cardfont{b})$。于是 $\cardfont{a}$ 是无限的，且
$1 \leq \cardfont{b} \leq \cardfont{a}$。因此，由
\olref[opps]{cardopsmonotone} 和 \olref{alphatimesalpha} 得：
'''+lines(f,(117,123))+r'''
\end{proof}\noindent''','The argument for the sum did not supply the lower and upper bounds for the product. Use both lines of the accepted calculation and its two references.','incomplete proof')
f='content/set-theory/card-arithmetic/expotough.tex'
change('powerset',f,(59,60),r'\olref[opps]{cantorcor}',r'\olref[opps]{lem:SizePowerset2Exp}','The upper estimate cites the powerset exponential lemma. The subsequent strict inequality still cites the Cantor corollary.','wrong reference')
f='content/computability/recursive-functions/primes.tex'
change('remainder',f,(17,18),r'若 $x\mid y$ 不成立，就写作',r'若 $x\mid y$ 不成立，即 $x$ 除以 $y$ 的余数 $> 0$，就写作','The parenthesis went directly from failure of divisibility to its notation. Restore the omitted remainder clause with its accepted operand order.')
finding('remainder',f,(17,18),r'The remainder interchanges the divisor and dividend.',r'For \(x>0\) take the remainder of \(y\) divided by \(x\).','#475',r'For \(x=2,y=4\), divisibility holds while division in the printed order has positive remainder. The existing Chinese text had neither version of that clause.')
