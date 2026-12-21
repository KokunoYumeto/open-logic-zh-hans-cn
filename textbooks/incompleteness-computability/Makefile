# 不完备性与可计算性：哥德尔不完备性定理开放导论
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: ic-screen-zh.pdf ic-print-zh.pdf ic-print-cover-zh.pdf index.html

print: ic-print-zh.pdf ic-print-cover-zh.pdf

# the cover reads the number of pages of the print version
ic-print-cover-zh.pdf: ic-print-zh.pdf

%-zh.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html ic-screen-zh.pdf
	convert ic-screen-zh.pdf[0] ic.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c ic-screen.tex ic-print.tex ic-print-cover.tex
