# SPDX-License-Identifier: MIT
from edit import *
assert ed=='zh-Hans'
f='content/history/biographies/gerhard-gentzen.tex'
replace('gentzen-date',f,(49,50),35,lines(f,35,base).replace('当地的新当局拘押了根岑及大学的其他教授。','1945年5月7日，当地的新当局拘押了根岑及大学的其他成员。'),'The arrest account omitted the specified day and month and restricted other members of the university to professors. Match the dated custody sentence in hunk 158.')
