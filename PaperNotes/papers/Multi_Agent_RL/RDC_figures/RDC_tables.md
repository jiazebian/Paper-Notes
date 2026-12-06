# RDC 完整实验表格

> 本文件由论文 LaTeX 源码机械提取；嵌入在 [[PaperNotes/Multi_Agent_RL/RDC|RDC]] 中。数值、行列和原始表注均未删减。

## Table 1: Mean Environment parameters.

~~~latex
\begin{table}
\centering
\caption{Mean Environment parameters.}\label{tb1}
\scriptsize
\begin{tabular}{
    >{\raggedright\arraybackslash}p{0.2\textwidth} 
    >{\raggedleft\arraybackslash}p{0.1\textwidth} 
    >{\raggedright\arraybackslash}p{0.2\textwidth} 
    >{\raggedleft\arraybackslash}p{0.1\textwidth} 
}
    \toprule
    \multicolumn{2}{c}{\textbf{MPE}} & \multicolumn{2}{c}{\textbf{SMAC}} \\
    \cmidrule(lr){1-2}\cmidrule(lr){3-4}
    Parameter & Value & Parameter & Value \\
    \midrule
    time\_limit & 25 & difficulty & 7 \\
    obs\_agent\_id & True & obs\_agent\_id & True \\
    obs\_last\_action & False & obs\_last\_action & True \\
    & & state\_last\_action & True \\
    & & state\_timestep\_number & False \\
    & & conic\_fov & False \\
    \bottomrule
\end{tabular}
\end{table}
~~~

## Table 2: Mean Training parameters.

~~~latex
\begin{table}
\centering
\caption{Mean Training parameters.}\label{tb2}
\scriptsize
\begin{tabular}{
    >{\raggedright\arraybackslash}p{0.2\textwidth} 
    >{\raggedleft\arraybackslash}p{0.15\textwidth} 
    >{\raggedright\arraybackslash}p{0.2\textwidth} 
    >{\raggedleft\arraybackslash}p{0.15\textwidth} 
}
    \toprule
    \multicolumn{2}{c}{\textbf{MPE}} & \multicolumn{2}{c}{\textbf{SMAC}} \\
    \cmidrule(lr){1-2}\cmidrule(lr){3-4}
    Parameter & Value & Parameter & Value \\
    \midrule
    t\_max & 5e6/1e7 & t\_max & 6e6 \\
    test\_nepisode & 64 & test\_nepisode & 32 \\
    batch\_size & 32 & batch\_size & 128 \\
    epsilon\_anneal\_time & 5e4 & epsilon\_anneal\_time & 1e5/5e6 \\
    standardise\_rewards & True & standardise\_rewards & False \\
    actor\_model & GRU & actor\_model & GRU \\
    target\_update\_interval & 200 & target\_update\_interval & 200 \\
    mixing\_embed\_dim & 32 & mixing\_embed\_dim & 32 \\
    hypernet\_embed & 64 & hypernet\_embed & 64 \\
    actor\_hidden\_dim & 64 & actor\_hidden\_dim & 64 \\
    td\_lambda & 0.6 & td\_lambda & 0.6/0.3 \\
    rl\_learning\_rate & 1e-3 & rl\_learning\_rate & 1e-3 \\
    compensator\_model & GRU/Transformer & compensator\_model & GRU/Transformer \\
    compensator\_hidden\_dim & 64 & compensator\_hidden\_dim & 64 \\
    compensator\_mode & None/Flash/Echo & compensator\_mode & None/Flash/Echo \\
    compensator\_learning\_rate & 1e-3 & compensator\_learning\_rate & 1e-3 \\
    delay\_type & unfixed & delay\_type & unfixed \\
    delay\_value & 6 & delay\_value & 3 \\
    delay\_scope & 3 & delay\_scope & 3 \\
    use\_history & True/False & use\_history & True/False \\
    history\_length & 9 & history\_length & 6 \\
    delay\_reconciled & True/False & delay\_reconciled & True/False \\
    curriculum\_start\_value & 0 & curriculum\_start\_value & 1/0 \\
    curriculum\_end\_value & 0 & curriculum\_end\_value & 0 \\
    curriculum\_start\_step & 1e6 & curriculum\_start\_value & 1e6 \\
    curriculum\_end\_step & 3e6 & curriculum\_end\_step & 4e6 \\
    distillation\_start\_value & 1/0 & distillation\_start\_value & 1/0 \\
    distillation\_end\_value & 0 & distillation\_end\_value & 0 \\
    distillation\_start\_step & 2e6/3e6 & distillation\_start\_value & 2e6 \\
    distillation\_end\_step & 4e6/7e6 & distillation\_end\_step & 4e6 \\
    \bottomrule
\end{tabular}
\end{table}
~~~

## Table 3: Performance comparison with teacher forcing enabled and disabled.

~~~latex
\begin{table}[htbp]
  \centering
  \caption{Performance comparison with teacher forcing enabled and disabled.}
  \label{tb3}
  \scriptsize
  \begin{tabular}{l*{8}{c}}
    \toprule
    & \multicolumn{3}{c}{Fixed Delay Value} & 0 & 3 & 6 & 9 & 12 \\
    \midrule
    & TF & DR & H & \multicolumn{5}{c}{TAG} \\
    \midrule
    Echo & \checkmark & \checkmark & \checkmark & \(190.9\pm26.0\) & \(175.8\pm29.7\) & \(168.8\pm23.4\) & \(161.7\pm25.4\) & \(158.5\pm25.9\) \\
    Echo & & \checkmark & \checkmark & \(185.9\pm23.4\) & \(175.1\pm30.3\) & \(176.9\pm29.9\) & \(167.3\pm24.0\) & \(155.5\pm25.4\) \\
    \midrule
    & TF & DR & H & \multicolumn{5}{c}{SPREAD} \\
    \midrule
    Echo & \checkmark & \checkmark & \checkmark & \(-34.2\pm2.2\) & \(-34.1\pm1.9\) & \(-34.2\pm2.0\) & \(-35.3\pm2.2\) & \(-35.4\pm2.1\) \\
    Echo & & \checkmark & \checkmark & \(-33.6\pm1.7\) & \(-33.8\pm2.2\) & \(-34.3\pm1.5\) & \(-35.4\pm1.9\) & \(-36.6\pm1.7\) \\
    \bottomrule
  \end{tabular}
\end{table}
~~~

## Table 4: Fixed delay test results (rewards) of MPE with baseline algorithm FT-QMIX.

~~~latex
\begin{table}[htbp]
  \centering
  \caption{Fixed delay test results (rewards) of MPE with baseline algorithm FT-QMIX.}
  \label{tb4}
  \scriptsize
  \begin{tabular}{l*{8}{c}}
    \toprule
    & \multicolumn{3}{c}{Fixed Delay Value} & 0 & 3 & 6 & 9 & 12 \\
    \midrule
    & DR & H & KD & \multicolumn{5}{c}{TAG} \\
    \midrule
    Oracle & & & & \(\mathbf{213.4\pm33.5}\) & \(136.2\pm23.0\) & \(84.5\pm16.9\) & \(70.1\pm11.1\) & \(66.1\pm13.3\) \\
    Base & & & & \(110.2\pm17.7\) & \(135.2\pm22.5\) & \(125.4\pm22.8\) & \(112.6\pm20.7\) & \(101.5\pm19.6\) \\
    Base & \checkmark & & & \(135.1\pm26.7\) & \(156.9\pm23.2\) & \(142.3\pm22.3\) & \(120.9\pm20.8\) & \(111.7\pm17.5\) \\
    Flash & \checkmark & & & \(176.6\pm27.7\) & \(177.5\pm34.2\) & \(150.4\pm22.5\) & \(132.8\pm21.6\) & \(127.8\pm23.7\) \\
    Flash & \checkmark & \checkmark & & \(188.0\pm26.6\) & \(180.4\pm24.7\) & \(166.7\pm29.0\) & \(168.5\pm28.2\) & \(149.9\pm26.3\) \\
    \textbf{Flash} & \checkmark & \checkmark & \checkmark & \(\mathbf{213.7\pm30.8}\) & \(\mathbf{194.8\pm27.5}\) & \(\mathbf{182.5\pm32.0}\) & \(\mathbf{169.8\pm23.9}\) & \(\mathbf{150.9\pm24.1}\) \\
    Echo & \checkmark & & & \(194.2\pm29.0\) & \(187.6\pm29.0\) & \(173.8\pm22.6\) & \(160.7\pm30.1\) & \(163.7\pm27.5\) \\
    Echo & \checkmark & \checkmark & & \(185.9\pm23.4\) & \(175.1\pm30.3\) & \(176.9\pm29.9\) & \(167.3\pm24.0\) & \(155.5\pm25.4\) \\
    Echo & \checkmark & & \checkmark & \(206.5\pm34.0\) & \(197.9\pm28.5\) & \(184.7\pm32.4\) & \(175.6\pm22.9\) & \(165.2\pm28.0\) \\
    \textbf{Echo} & \checkmark & \checkmark & \checkmark & \(\mathbf{209.8\pm32.3}\) & \(\mathbf{200.8\pm25.1}\) & \(\mathbf{182.9\pm36.6}\) & \(\mathbf{176.2\pm24.8}\) & \(\mathbf{160.5\pm29.5}\) \\
    \midrule
    & DR & H & KD & \multicolumn{5}{c}{SPREAD} \\
    \midrule
    Oracle & & & & \(\mathbf{-33.1\pm2.0}\) & \(-37.6\pm2.2\) & \(-48.8\pm2.0\) & \(-59.9\pm2.9\) & \(-67.2\pm3.2\) \\
    Base & & & & \(-40.4\pm2.2\) & \(-38.1\pm1.8\) & \(-40.3\pm2.4\) & \(-44.2\pm2.2\) & \(-46.5\pm2.3\) \\
    Base & \checkmark & & & \(-41.1\pm2.4\) & \(-39.2\pm1.8\) & \(-41.0\pm2.5\) & \(-44.7\pm2.0\) & \(-49.2\pm2.9\) \\
    Flash & \checkmark & & & \(-37.7\pm1.7\) & \(-37.8\pm2.3\) & \(-39.3\pm1.9\) & \(-40.1\pm2.1\) & \(-40.0\pm2.3\) \\
    Flash & \checkmark & \checkmark & & \(-33.9\pm1.8\) & \(-34.2\pm2.0\) & \(-33.1\pm1.9\) & \(-34.4\pm1.8\) & \(-35.8\pm1.8\) \\
    \textbf{Flash} & \checkmark & \checkmark & \checkmark & \(\mathbf{-31.7\pm2.0}\) & \(\mathbf{-32.0\pm1.6}\) & \(\mathbf{-32.4\pm2.3}\) & \(\mathbf{-33.2\pm2.3}\) & \(\mathbf{-35.4\pm2.0}\) \\
    Echo & \checkmark & & & \(-36.3\pm2.2\) & \(-36.6\pm2.3\) & \(-36.2\pm1.9\) & \(-36.8\pm1.7\) & \(-37.4\pm2.2\) \\
    Echo & \checkmark & \checkmark & & \(-33.6\pm1.7\) & \(-33.8\pm2.2\) & \(-34.3\pm1.5\) & \(-35.4\pm1.9\) & \(-36.6\pm1.7\) \\
    Echo & \checkmark & & \checkmark & \(-32.2\pm1.6\) & \(-33.0\pm2.3\) & \(-33.3\pm1.8\) & \(-33.3\pm2.2\) & \(-33.9\pm1.9\) \\
    \textbf{Echo} & \checkmark & \checkmark & \checkmark & \(\mathbf{-31.8\pm1.9}\) & \(\mathbf{-32.0\pm2.0}\) & \(\mathbf{-32.3\pm1.9}\) & \(\mathbf{-33.1\pm2.1}\) & \(\mathbf{-33.2\pm2.2}\) \\
    \midrule
    & DR & H & KD & \multicolumn{5}{c}{REFERENCE} \\
    \midrule
    Oracle & & & & \(\mathbf{-17.6\pm1.2}\) & \(-22.5\pm1.2\) & \(-31.1\pm1.1\) & \(-38.2\pm1.5\) & \(-43.7\pm1.9\) \\
    Base & & & & \(-29.5\pm1.5\) & \(-28.6\pm1.5\) & \(-30.3\pm1.7\) & \(-34.3\pm1.5\) & \(-36.8\pm1.8\) \\
    Base & \checkmark & & & \(-28.9\pm1.8\) & \(-26.1\pm1.6\) & \(-27.7\pm1.7\) & \(-30.9\pm1.7\) & \(-34.7\pm1.6\) \\
    Flash & \checkmark & & & \(-34.5\pm2.1\) & \(-34.2\pm2.0\) & \(-34.8\pm2.1\) & \(-34.9\pm2.3\) & \(-35.1\pm2.2\) \\
    Flash & \checkmark & \checkmark & & \(-17.1\pm1.3\) & \(-17.4\pm1.5\) & \(-17.3\pm1.2\) & \(-18.0\pm1.5\) & \(-20.0\pm1.2\) \\
    \textbf{Flash} & \checkmark & \checkmark & \checkmark & \(\mathbf{-16.8\pm1.3}\) & \(\mathbf{-17.0\pm1.3}\) & \(\mathbf{-16.7\pm1.1}\) & \(\mathbf{-17.6\pm1.1}\) & \(\mathbf{-19.6\pm1.7}\) \\
    Echo & \checkmark & & & \(-19.1\pm1.4\) & \(-18.0\pm1.4\) & \(-19.0\pm1.4\) & \(-19.0\pm1.4\) & \(-19.1\pm1.6\) \\
    Echo & \checkmark & \checkmark & & \(-18.4\pm1.2\) & \(-18.5\pm1.5\) & \(-18.5\pm1.1\) & \(-18.7\pm1.4\) & \(-20.2\pm1.4\) \\
    Echo & \checkmark & & \checkmark & \(-20.6\pm1.2\) & \(-20.9\pm1.4\) & \(-21.3\pm1.3\) & \(-22.2\pm1.1\) & \(-22.2\pm1.2\) \\
    \textbf{Echo} & \checkmark & \checkmark & \checkmark & \(\mathbf{-16.7\pm1.4}\) & \(\mathbf{-16.9\pm1.1}\) & \(\mathbf{-16.9\pm1.2}\) & \(\mathbf{-17.6\pm1.2}\) & \(\mathbf{-18.7\pm1.4}\) \\
    \bottomrule
  \end{tabular}
\end{table}
~~~

## Table 5: Unfixed delay test results (rewards) of MPE with baseline algorithm FT-QMIX.

~~~latex
\begin{table}[htbp]
  \centering
  \caption{Unfixed delay test results (rewards) of MPE with baseline algorithm FT-QMIX.}
  \label{tb5}
  \tiny
  \begin{tabular}{lc@{\hspace{0em}}c@{\hspace{0em}}*{7}{c}}
    \toprule
    & \multicolumn{3}{c}{Delay Range} & 3-9 & 6-12 & 3-9 & 6-12 & 3-9 & 6-12 \\
    \midrule
    & ~DR~ & ~H~ & ~KD~ & \multicolumn{2}{c}{TAG} & \multicolumn{2}{c}{SPREAD} & \multicolumn{2}{c}{REFERENCE} \\
    \midrule
    Oracle & & & & \(92.3\pm15.2\) & \(74.8\pm13.5\) & \(-45.9\pm1.8\) & \(-56.4\pm2.1\) & \(-28.3\pm1.2\) & \(-36.1\pm1.4\) \\
    Base & & & & \(127.0\pm18.8\) & \(113.6\pm19.9\) & \(-39.6\pm2.0\) & \(-42.2\pm2.5\) & \(-29.9\pm1.6\) & \(-33.2\pm2.0\) \\
    Base & \checkmark & & & \(144.6\pm21.1\) & \(132.4\pm19.7\) & \(-40.5\pm2.2\) & \(-44.0\pm2.3\) & \(-27.4\pm1.6\) & \(-30.4\pm1.9\) \\
    Flash & \checkmark & & & \(161.5\pm29.4\) & \(151.4\pm27.4\) & \(-38.8\pm2.3\) & \(-39.2\pm2.6\) & \(-34.9\pm2.0\) & \(-35.2\pm2.0\) \\
    Flash & \checkmark & \checkmark & & \(180.3\pm28.3\) & \(165.4\pm26.1\) & \(-33.7\pm2.0\) & \(-34.5\pm1.9\) & \(-17.1\pm1.1\) & \(-18.2\pm1.3\) \\
    \textbf{Flash} & \checkmark & \checkmark & \checkmark & \(\mathbf{188.6\pm31.1}\) & \(\mathbf{166.9\pm30.9}\) & \(\mathbf{-32.0\pm1.9}\) & \(\mathbf{-33.0\pm2.3}\) & \(\mathbf{-17.0\pm1.4}\) & \(\mathbf{-17.2\pm1.4}\) \\
    Echo & \checkmark & & & \(175.1\pm25.0\) & \(165.5\pm24.5\) & \(-36.7\pm2.2\) & \(-36.9\pm2.2\) & \(-18.6\pm1.3\) & \(-18.9\pm1.3\) \\
    Echo & \checkmark & \checkmark & & \(177.1\pm21.9\) & \(166.8\pm27.4\) & \(-34.2\pm2.0\) & \(-35.1\pm1.9\) & \(-18.3\pm1.2\) & \(-18.9\pm1.2\) \\
    Echo & \checkmark & & \checkmark & \(178.9\pm27.0\) & \(180.0\pm20.7\) & \(-32.1\pm2.2\) & \(-33.2\pm1.9\) & \(-21.4\pm1.0\) & \(-21.6\pm1.3\) \\
    \textbf{Echo} & \checkmark & \checkmark & \checkmark & \(\mathbf{189.2\pm22.3}\) & \(\mathbf{178.3\pm21.1}\) & \(\mathbf{-31.4\pm1.9}\) & \(\mathbf{-32.5\pm1.4}\) & \(\mathbf{-17.0\pm1.2}\) & \(\mathbf{-17.4\pm1.1}\) \\
    \bottomrule
  \end{tabular}
\end{table}
~~~

## Table 6: Fixed delay test results of SMAC (win rates) with baseline algorithm FT-QMIX.

~~~latex
\begin{table}[htbp]
  \centering
  \caption{Fixed delay test results of SMAC (win rates) with baseline algorithm FT-QMIX.}
  \label{tb6}
  \scriptsize
  \begin{tabular}{l*{9}{c}}
    \toprule
    & \multicolumn{4}{c}{Fixed Delay Value} & 0 & 2 & 4 & 6 & 8 \\
    \midrule
    & C & DR & H & KD & \multicolumn{5}{c}{3s\_vs\_5z} \\
    \midrule
    Oracle & & & & & \(\mathbf{99.7\pm1.2}\) & \(64.6\pm9.3\) & \(26.6\pm7.9\) & \(1.9\pm2.4\) & \(0.1\pm0.5\) \\
    Base & & & & & \(82.9\pm6.2\) & \(79.3\pm8.1\) & \(84.9\pm6.1\) & \(69.9\pm9.1\) & \(65.0\pm9.1\) \\
    Base & \checkmark & & & & \(97.0\pm2.6\) & \(95.5\pm2.9\) & \(95.1\pm3.6\) & \(93.8\pm4.5\) & \(88.4\pm4.8\) \\
    Base & & \checkmark & & & \(97.0\pm2.7\) & \(98.0\pm2.0\) & \(92.3\pm5.8\) & \(74.8\pm8.3\) & \(33.0\pm10.5\) \\
    Base & \checkmark & \checkmark & & & \(92.4\pm3.6\) & \(96.8\pm2.8\) & \(80.6\pm5.9\) & \(44.5\pm8.9\) & \(4.5\pm3.4\) \\
    Flash & \checkmark & \checkmark & & & \(95.0\pm4.3\) & \(96.6\pm3.0\) & \(91.4\pm5.0\) & \(78.1\pm6.2\) & \(37.7\pm10.2\) \\
    Flash & \checkmark & \checkmark & \checkmark & & \(98.8\pm2.1\) & \(97.3\pm2.9\) & \(93.4\pm4.5\) & \(83.6\pm6.5\) & \(43.5\pm7.9\) \\
    \textbf{Flash} & & \checkmark & \checkmark & \checkmark & \(\mathbf{99.8\pm0.7}\) & \(\mathbf{99.3\pm1.9}\) & \(\mathbf{99.4\pm1.2}\) & \(\mathbf{94.9\pm3.4}\) & \(\mathbf{82.9\pm5.4}\) \\
    Echo & \checkmark & \checkmark & & & \(96.3\pm2.8\) & \(97.1\pm2.7\) & \(94.6\pm3.8\) & \(83.6\pm6.3\) & \(24.7\pm8.5\) \\
    Echo & \checkmark & \checkmark & \checkmark & & \(98.5\pm2.2\) & \(98.8\pm1.8\) & \(96.6\pm2.8\) & \(84.2\pm6.7\) & \(60.9\pm8.0\) \\
    \textbf{Echo} & & \checkmark & \checkmark & \checkmark & \(\mathbf{99.8\pm0.8}\) & \(\mathbf{99.8\pm0.7}\) & \(\mathbf{99.8\pm0.8}\) & \(\mathbf{97.1\pm2.7}\) & \(\mathbf{80.0\pm8.1}\) \\
    \midrule
    & C & DR & H & KD & \multicolumn{5}{c}{5m\_vs\_6m} \\
    \midrule
    Oracle & & & & & \(\mathbf{84.8\pm6.7}\) & \(0.0\pm0.0\) & \(0.0\pm0.0\) & \(0.0\pm0.0\) & \(0.0\pm0.0\) \\
    Base & & & & & \(0.5\pm1.1\) & \(0.4\pm1.0\) & \(0.9\pm1.6\) & \(0.5\pm1.3\) & \(0.1\pm0.5\) \\
    Base & \checkmark & & & & \(1.1\pm1.6\) & \(2.7\pm2.9\) & \(3.4\pm3.5\) & \(2.3\pm2.8\) & \(0.7\pm1.6\) \\
    Base & & \checkmark & & & \(7.3\pm5.1\) & \(15.9\pm6.2\) & \(12.1\pm5.4\) & \(0.4\pm1.0\) & \(0.1\pm0.5\) \\
    Base & \checkmark & \checkmark & & & \(58.1\pm9.0\) & \(80.2\pm7.1\) & \(57.2\pm10.8\) & \(20.5\pm8.1\) & \(3.0\pm2.8\) \\
    Flash & \checkmark & \checkmark & & & \(83.2\pm6.4\) & \(80.6\pm7.4\) & \(73.7\pm7.7\) & \(59.9\pm9.5\) & \(36.6\pm8.4\) \\
    Flash & \checkmark & \checkmark & \checkmark & & \(84.8\pm4.4\) & \(81.9\pm6.4\) & \(78.4\pm6.4\) & \(43.9\pm7.8\) & \(5.8\pm4.3\) \\
    \textbf{Flash} & & \checkmark & \checkmark & \checkmark & \(\mathbf{85.5\pm5.7}\) & \(\mathbf{84.6\pm6.8}\) & \(\mathbf{82.5\pm6.1}\) & \(\mathbf{62.3\pm7.7}\) & \(\mathbf{40.1\pm9.8}\) \\
    Echo & \checkmark & \checkmark & & & \(81.9\pm7.2\) & \(78.4\pm7.1\) & \(74.7\pm7.3\) & \(58.4\pm10.2\) & \(44.7\pm8.3\) \\
    Echo & \checkmark & \checkmark & \checkmark & & \(73.4\pm7.1\) & \(65.2\pm7.9\) & \(63.1\pm9.8\) & \(39.8\pm7.8\) & \(23.4\pm7.7\) \\
    \textbf{Echo} & & \checkmark & \checkmark & \checkmark & \(\mathbf{86.3\pm6.5}\) & \(\mathbf{85.2\pm5.0}\) & \(\mathbf{79.9\pm7.7}\) & \(\mathbf{65.2\pm8.9}\) & \(\mathbf{51.8\pm8.6}\) \\
    \midrule
    & C & DR & H & KD & \multicolumn{5}{c}{6h\_vs\_8z} \\
    \midrule
    Oracle & & & & & \(\mathbf{92.0\pm4.0}\) & \(0.5\pm1.2\) & \(0.0\pm0.0\) & \(0.0\pm0.0\) & \(0.0\pm0.0\) \\
    Base & & & & & \(0.6\pm1.2\) & \(1.0\pm1.9\) & \(0.7\pm1.5\) & \(0.1\pm0.5\) & \(0.0\pm0.0\) \\
    Base & \checkmark & & & & \(4.4\pm3.1\) & \(3.8\pm3.5\) & \(2.4\pm2.6\) & \(1.4\pm1.8\) & \(0.7\pm1.5\) \\
    Base & & \checkmark & & & \(3.1\pm2.5\) & \(4.1\pm3.8\) & \(2.1\pm2.7\) & \(0.4\pm1.0\) & \(0.2\pm1.0\) \\
    Base & \checkmark & \checkmark & & & \(50.8\pm9.1\) & \(70.6\pm9.2\) & \(12.7\pm6.1\) & \(2.7\pm3.5\) & \(0.3\pm0.9\) \\
    Flash & \checkmark & \checkmark & & & \(77.5\pm6.6\) & \(70.7\pm9.0\) & \(29.7\pm10.9\) & \(4.6\pm3.6\) & \(0.5\pm1.4\) \\
    Flash & \checkmark & \checkmark & \checkmark & & \(85.3\pm7.1\) & \(72.1\pm8.6\) & \(30.6\pm7.9\) & \(5.9\pm4.4\) & \(1.2\pm2.4\) \\
    \textbf{Flash} & & \checkmark & \checkmark & \checkmark & \(\mathbf{90.6\pm5.1}\) & \(\mathbf{81.6\pm6.1}\) & \(\mathbf{43.1\pm8.7}\) & \(\mathbf{12.6\pm6.1}\) & \(\mathbf{3.4\pm3.4}\) \\
    Echo & \checkmark & \checkmark & & & \(86.6\pm7.2\) & \(82.0\pm7.3\) & \(40.8\pm9.6\) & \(11.2\pm5.6\) & \(2.9\pm3.1\) \\
    Echo & \checkmark & \checkmark & \checkmark & & \(86.7\pm6.2\) & \(71.0\pm8.2\) & \(19.1\pm6.8\) & \(5.1\pm4.3\) & \(0.6\pm1.2\) \\
    \textbf{Echo} & & \checkmark & \checkmark & \checkmark & \(\mathbf{94.1\pm4.1}\) & \(\mathbf{89.3\pm6.3}\) & \(\mathbf{57.6\pm10.7}\) & \(\mathbf{19.5\pm6.7}\) & \(\mathbf{6.2\pm5.1}\) \\
    \bottomrule
  \end{tabular}
\end{table}
~~~

## Table 7: Unfixed delay test results (win rates) of SMAC with baseline algorithm FT-QMIX.

~~~latex
\begin{table}[htbp]
  \centering
  \caption{Unfixed delay test results (win rates) of SMAC with baseline algorithm FT-QMIX.}
  \label{tb7}
  \tiny
  \begin{tabular}{lc@{\hspace{0em}}c@{\hspace{0em}}c@{\hspace{0em}}*{7}{c}}
    \toprule
    & \multicolumn{4}{c}{Delay Range} & 0-6 & 3-9 & 0-6 & 3-9 & 0-6 & 3-9 \\
    \midrule
    & ~C~ & ~DR~ & ~H~ & ~KD~ & \multicolumn{2}{c}{3s\_vs\_5z} \\
    \midrule
    Oracle & & & & & \(62.2\pm7.8\) & \(16.2\pm6.4\) & \(0.0\pm0.0\) & \(0.0\pm0.0\) & \(2.9\pm3.2\) & \(0.0\pm0.0\) \\
    Base & & & & & \(83.4\pm6.5\) & \(77.5\pm6.4\) & \(0.7\pm1.3\) & \(0.5\pm1.4\) & \(0.5\pm1.2\) & \(0.4\pm1.0\) \\
    Base & \checkmark & & & & \(95.9\pm3.1\) & \(94.8\pm3.7\) & \(2.1\pm2.1\) & \(2.0\pm2.3\) & \(5.5\pm3.9\) & \(1.3\pm1.7\) \\
    Base & & \checkmark & & & \(98.1\pm1.7\) & \(84.8\pm6.2\) & \(15.2\pm7.6\) & \(4.1\pm3.2\) & \(2.3\pm2.7\) & \(0.9\pm1.4\) \\
    Base & \checkmark & \checkmark & & & \(97.0\pm2.6\) & \(74.7\pm7.4\) & \(79.0\pm8.4\) & \(45.4\pm8.5\) & \(68.6\pm11.8\) & \(7.2\pm5.4\) \\
    Flash & \checkmark & \checkmark & & & \(96.5\pm3.7\) & \(92.4\pm5.4\) & \(78.5\pm6.3\) & \(71.1\pm7.8\) & \(67.1\pm8.1\) & \(13.7\pm6.6\) \\
    Flash & \checkmark & \checkmark & \checkmark & & \(97.2\pm2.9\) & \(90.6\pm4.8\) & \(83.7\pm6.6\) & \(73.5\pm7.8\) & \(73.8\pm6.4\) & \(22.3\pm8.1\) \\
    \textbf{Flash} & & \checkmark & \checkmark & \checkmark & \(\mathbf{99.7\pm0.9}\) & \(\mathbf{98.2\pm2.6}\) & \(\mathbf{83.0\pm7.0}\) & \(\mathbf{76.6\pm7.6}\) & \(\mathbf{80.7\pm7.1}\) & \(\mathbf{28.9\pm7.6}\) \\
    Echo & \checkmark & \checkmark & & & \(98.9\pm2.0\) & \(95.5\pm3.8\) & \(80.2\pm7.8\) & \(66.9\pm8.6\) & \(78.8\pm7.1\) & \(27.5\pm9.4\) \\
    Echo & \checkmark & \checkmark & \checkmark & & \(98.9\pm1.6\) & \(96.2\pm3.3\) & \(74.5\pm7.1\) & \(59.5\pm8.8\) & \(79.5\pm7.9\) & \(17.3\pm6.8\) \\
    \textbf{Echo} & & \checkmark & \checkmark & \checkmark & \(\mathbf{99.8\pm0.7}\) & \(\mathbf{98.8\pm1.8}\) & \(\mathbf{84.5\pm6.3}\) & \(\mathbf{76.6\pm6.8}\) & \(\mathbf{89.3\pm5.3}\) & \(\mathbf{45.2\pm10.9}\) \\
    \bottomrule
  \end{tabular}
\end{table}
~~~

## Table 8: Fixed delay test results of SMAC (rewards) with baseline algorithm FT-QMIX.

~~~latex
\begin{table}[htbp]
  \centering
  \caption{Fixed delay test results of SMAC (rewards) with baseline algorithm FT-QMIX.}
  \label{tb8}
  \scriptsize
  \begin{tabular}{l*{9}{c}}
    \toprule
    & \multicolumn{4}{c}{Fixed Delay Value} & 0 & 2 & 4 & 6 & 8 \\
    \midrule
    & C & DR & H & KD & \multicolumn{5}{c}{3s\_vs\_5z} \\
    \midrule
    Oracle & & & & & \(\mathbf{21.0\pm0.1}\) & \(21.3\pm0.4\) & \(19.0\pm0.7\) & \(12.6\pm0.6\) & \(9.6\pm0.6\) \\
    Base & & & & & \(21.9\pm0.5\) & \(21.8\pm0.4\) & \(21.5\pm0.4\) & \(21.6\pm0.5\) & \(21.4\pm0.6\) \\
    Base & \checkmark & & & & \(21.6\pm0.2\) & \(21.7\pm0.2\) & \(21.5\pm0.2\) & \(21.4\pm0.2\) & \(21.8\pm0.3\) \\
    Base & & \checkmark & & & \(21.7\pm0.2\) & \(21.6\pm0.2\) & \(22.1\pm0.3\) & \(21.9\pm0.5\) & \(17.7\pm1.1\) \\
    Base & \checkmark & \checkmark & & & \(21.4\pm0.2\) & \(21.4\pm0.2\) & \(21.5\pm0.3\) & \(19.5\pm0.7\) & \(13.5\pm0.7\) \\
    Flash & \checkmark & \checkmark & & & \(21.4\pm0.2\) & \(21.4\pm0.2\) & \(21.4\pm0.3\) & \(21.4\pm0.4\) & \(19.3\pm0.8\) \\
    Flash & \checkmark & \checkmark & \checkmark & & \(21.2\pm0.2\) & \(21.4\pm0.1\) & \(21.5\pm0.2\) & \(21.8\pm0.3\) & \(19.7\pm0.6\) \\
    \textbf{Flash} & & \checkmark & \checkmark & \checkmark & \(\mathbf{21.1\pm0.1}\) & \(\mathbf{21.1\pm0.1}\) & \(\mathbf{21.3\pm0.1}\) & \(\mathbf{21.8\pm0.3}\) & \(\mathbf{21.8\pm0.}3\) \\
    Echo & \checkmark & \checkmark & & & \(21.2\pm0.2\) & \(21.2\pm0.2\) & \(21.3\pm0.2\) & \(21.2\pm0.3\) & \(17.9\pm0.8\) \\
    Echo & \checkmark & \checkmark & \checkmark & & \(21.2\pm0.1\) & \(21.3\pm0.1\) & \(21.4\pm0.2\) & \(21.7\pm0.3\) & \(20.5\pm0.4\) \\
    \textbf{Echo} & & \checkmark & \checkmark & \checkmark & \(\mathbf{21.0\pm0.1}\) & \(\mathbf{21.1\pm0.1}\) & \(\mathbf{21.2\pm0.1}\) & \(\mathbf{21.3\pm0.1}\) & \(\mathbf{21.3\pm0.4}\) \\
    \midrule
    & C & DR & H & KD & \multicolumn{5}{c}{5m\_vs\_6m} \\
    \midrule
    Oracle & & & & & \(\mathbf{18.5\pm0.6}\) & \(4.8\pm0.1\) & \(4.0\pm0.1\) & \(3.7\pm0.1\) & \(3.4\pm0.1\) \\
    Base & & & & & \(8.5\pm0.2\) & \(8.4\pm0.2\) & \(8.4\pm0.3\) & \(8.3\pm0.3\) & \(8.0\pm0.2\) \\
    Base & \checkmark & & & & \(8.4\pm0.3\) & \(9.1\pm0.4\) & \(9.2\pm0.4\) & \(8.9\pm0.4\) & \(8.4\pm0.3\) \\
    Base & & \checkmark & & & \(9.3\pm0.7\) & \(10.8\pm0.7\) & \(10.2\pm0.6\) & \(7.5\pm0.3\) & \(6.5\pm0.2\) \\
    Base & \checkmark & \checkmark & & & \(18.0\pm0.7\) & \(15.8\pm1.1\) & \(12.0\pm0.8\) & \(9.2\pm0.4\) \\
    Flash & \checkmark & \checkmark & & & \(18.3\pm0.7\) & \(18.1\pm0.8\) & \(17.4\pm0.8\) & \(16.1\pm0.9\) & \(13.7\pm0.9\) \\
    Flash & \checkmark & \checkmark & \checkmark & & \(18.5\pm0.4\) & \(18.1\pm0.7\) & \(17.8\pm0.7\) & \(14.4\pm0.8\) & \(9.9\pm0.5\) \\
    \textbf{Flash} & & \checkmark & \checkmark & \checkmark & \(\mathbf{18.6\pm0.5}\) & \(\mathbf{18.5\pm0.7}\) & \(\mathbf{18.3\pm0.6}\) & \(\mathbf{16.3\pm0.7}\) & \(\mathbf{13.9\pm1.0}\) \\
    Echo & \checkmark & \checkmark & & & \(18.2\pm0.7\) & \(17.8\pm0.7\) & \(17.5\pm0.7\) & \(15.8\pm1.0\) & \(14.3\pm0.9\) \\
    Echo & \checkmark & \checkmark & \checkmark & & \(17.4\pm0.7\) & \(16.6\pm0.8\) & \(16.3\pm1.0\) & \(13.8\pm0.8\) & \(11.9\pm0.8\) \\
    \textbf{Echo} & & \checkmark & \checkmark & \checkmark & \(\mathbf{18.6\pm0.7}\) & \(\mathbf{18.6\pm0.5}\) & \(\mathbf{18.0\pm0.8}\) & \(\mathbf{16.5\pm0.9}\) & \(\mathbf{15.1\pm0.9}\) \\
    \midrule
    & C & DR & H & KD & \multicolumn{5}{c}{6h\_vs\_8z} \\
    \midrule
    Oracle & & & & & \(\mathbf{19.6\pm0.2}\) & \(11.1\pm0.3\) & \(9.2\pm0.2\) & \(8.7\pm0.2\) & \(8.4\pm0.2\) \\
    Base & & & & & \(12.7\pm0.3\) & \(12.9\pm0.3\) & \(12.5\pm0.2\) & \(11.9\pm0.2\) & \(11.0\pm0.2\) \\
    Base & \checkmark & & & & \(14.0\pm0.3\) & \(14.0\pm0.3\) & \(13.6\pm0.3\) & \(13.2\pm0.2\) & \(12.9\pm0.3\) \\
    Base & & \checkmark & & & \(12.6\pm0.3\) & \(12.6\pm0.4\) & \(11.9\pm0.3\) & \(11.0\pm0.2\) & \(10.4\pm0.2\) \\
    Base & \checkmark & \checkmark & & & \(17.4\pm0.6\) & \(18.5\pm0.5\) & \(14.5\pm0.5\) & \(12.8\pm0.3\) & \(11.5\pm0.3\) \\
    Flash & \checkmark & \checkmark & & & \(18.9\pm0.3\) & \(18.5\pm0.4\) & \(16.0\pm0.8\) & \(13.3\pm0.4\) & \(11.9\pm0.3\) \\
    Flash & \checkmark & \checkmark & \checkmark & & \(19.3\pm0.3\) & \(18.6\pm0.5\) & \(16.1\pm0.5\) & \(13.6\pm0.5\) & \(12.4\pm0.4\) \\
    \textbf{Flash} & & \checkmark & \checkmark & \checkmark & \(\mathbf{19.6\pm0.2}\) & \(\mathbf{19.1\pm0.3}\) & \(\mathbf{16.9\pm0.5}\) & \(\mathbf{14.4\pm0.5}\) & \(\mathbf{13.0\pm0.4}\) \\
    Echo & \checkmark & \checkmark & & & \(19.4\pm0.3\) & \(19.2\pm0.4\) & \(16.8\pm0.6\) & \(14.3\pm0.5\) & \(13.0\pm0.4\) \\
    Echo & \checkmark & \checkmark & \checkmark & & \(19.4\pm0.3\) & \(18.6\pm0.5\) & \(15.1\pm0.6\) & \(13.2\pm0.4\) & \(12.0\pm0.3\) \\
    \textbf{Echo} & & \checkmark & \checkmark & \checkmark & \(\mathbf{19.7\pm0.2}\) & \(\mathbf{19.5\pm0.3}\) & \(\mathbf{17.8\pm0.5}\) & \(\mathbf{15.3\pm0.5}\) & \(\mathbf{13.6\pm0.5}\) \\
    \bottomrule
  \end{tabular}
\end{table}
~~~

## Table 9: Unfixed delay test results (rewards) of SMAC with baseline algorithm FT-QMIX.

~~~latex
\begin{table}[htbp]
  \centering
  \caption{Unfixed delay test results (rewards) of SMAC with baseline algorithm FT-QMIX.}
  \label{tb9}
  \tiny
  \begin{tabular}{lc@{\hspace{0em}}c@{\hspace{0em}}c@{\hspace{0em}}*{7}{c}}
    \toprule
    & \multicolumn{4}{c}{Delay Range} & 0-6 & 3-9 & 0-6 & 3-9 & 0-6 & 3-9 \\
    \midrule
    & ~C~ & ~DR~ & ~H~ & ~KD~ & \multicolumn{2}{c}{3s\_vs\_5z} & \multicolumn{2}{c}{5m\_vs\_6m} & \multicolumn{2}{c}{6h\_vs\_8z} \\
    \midrule
    Oracle & & & & & \(21.5\pm0.4\) & \(17.2\pm0.8\) & \(5.5\pm0.2\) & \(3.4\pm0.1\) & \(11.9\pm0.4\) & \(9.0\pm0.2\) \\
    Base & & & & & \(21.8\pm0.4\) & \(21.4\pm0.5\) & \(8.5\pm0.2\) & \(8.3\pm0.3\) & \(12.9\pm0.3\) & \(12.4\pm0.3\) \\
    Base & \checkmark & & & & \(21.5\pm0.2\) & \(21.5\pm0.2\) & \(9.0\pm0.3\) & \(9.0\pm0.3\) & \(14.2\pm0.3\) & \(13.4\pm0.2\) \\
    Base & & \checkmark & & & \(21.7\pm0.2\) & \(22.1\pm0.4\) & \(10.7\pm0.9\) & \(9.1\pm0.4\) & \(12.3\pm0.3\) & \(11.4\pm0.2\) \\
    Base & \checkmark & \checkmark & & & \(21.5\pm0.2\) & \(21.3\pm0.4\) & \(17.9\pm0.8\) & \(14.6\pm0.8\) & \(18.5\pm0.6\) & \(13.7\pm0.5\) \\
    Flash & \checkmark & \checkmark & & & \(21.4\pm0.2\) & \(21.7\pm0.2\) & \(17.8\pm0.7\) & \(17.2\pm0.8\) & \(18.4\pm0.5\) & \(14.6\pm0.6\) \\
    Flash & \checkmark & \checkmark & \checkmark & & \(21.3\pm0.1\) & \(21.6\pm0.2\) & \(18.4\pm0.6\) & \(17.3\pm0.8\) & \(18.7\pm0.4\) & \(15.3\pm0.6\) \\
    \textbf{Flash} & & \checkmark & \checkmark & \checkmark & \(\mathbf{21.1\pm0.1}\) & \(\mathbf{21.5\pm0.2}\) & \(\mathbf{18.4\pm0.7}\) & \(\mathbf{17.7\pm0.7}\) & \(\mathbf{19.1\pm0.3}\) & \(\mathbf{15.9\pm0.5}\) \\
    Echo & \checkmark & \checkmark & & & \(21.2\pm0.1\) & \(21.3\pm0.2\) & \(18.0\pm0.8\) & \(16.7\pm0.9\) & \(19.0\pm0.4\) & \(15.8\pm0.7\) \\
    Echo & \checkmark & \checkmark & \checkmark & & \(21.3\pm0.1\) & \(21.6\pm0.2\) & \(17.5\pm0.7\) & \(16.0\pm0.9\) & \(19.0\pm0.5\) & \(14.8\pm0.6\) \\
    \textbf{Echo} & & \checkmark & \checkmark & \checkmark & \(\mathbf{21.0\pm0.0}\) & \(\mathbf{21.2\pm0.1}\) & \(\mathbf{18.5\pm0.6}\) & \(\mathbf{17.7\pm0.7}\) & \(\mathbf{19.5\pm0.3}\) & \(\mathbf{17.2\pm0.6}\) \\
    \bottomrule
  \end{tabular}
\end{table}
~~~
