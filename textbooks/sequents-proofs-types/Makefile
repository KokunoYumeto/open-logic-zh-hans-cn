# 相继式、证明、类型：证明论开放导论
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: spt-screen-zh.pdf spt-print-zh.pdf spt-print-cover-zh.pdf index.html

print: spt-print-zh.pdf spt-print-cover-zh.pdf

# the cover reads the number of pages of the print version
spt-print-cover-zh.pdf: spt-print-zh.pdf

%-zh.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html spt-screen-zh.pdf
	convert spt-screen-zh.pdf[0] spt.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c spt-screen.tex spt-print.tex spt-print-cover.tex
