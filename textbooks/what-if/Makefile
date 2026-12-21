# 如果……会怎样？——非经典逻辑开放导论
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: wi-screen-zh.pdf wi-print-zh.pdf wi-print-cover-zh.pdf index.html

print: wi-print-zh.pdf wi-print-cover-zh.pdf

# the cover reads the number of pages of the print version
wi-print-cover-zh.pdf: wi-print-zh.pdf

%-zh.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html wi-screen-zh.pdf
	convert wi-screen-zh.pdf[0] wi.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c wi-screen.tex wi-print.tex wi-print-cover.tex
