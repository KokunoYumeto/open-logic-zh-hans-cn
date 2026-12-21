# 中级逻辑：开放导论
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: il-screen-zh.pdf il-print-zh.pdf il-print-cover-zh.pdf index.html

print: il-print-zh.pdf il-print-cover-zh.pdf

# the cover reads the number of pages of the print version
il-print-cover-zh.pdf: il-print-zh.pdf

%-zh.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html il-screen-zh.pdf
	convert il-screen-zh.pdf[0] il.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c il-screen.tex il-print.tex il-print-cover.tex
