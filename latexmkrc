# latexmk 的设置，用于完整版、教材以及各部分、章、节
$pdf_mode = 5;

# 在 PDF 文件名中加上语言代码：open-logic-complete-zh.pdf
$jobname = '%A-zh';

# 教材的术语表
add_cus_dep('glo','gls',0,'olgloss');
sub olgloss {
  my ($base)=@_;
  return system('makeindex','-s',"$base.ist",'-t',"$base.glg",'-o',"$base.gls","$base.glo");
}
