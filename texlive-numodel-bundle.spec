%global tl_name numodel-bundle
%global tl_revision 79602

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.8.0
Release:	%{tl_revision}.1
Summary:	Numerical physics models with Forrester diagrams and auto-sized plots
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/luatex/latex/numodel-bundle
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/numodel-bundle.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/numodel-bundle.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/numodel-bundle.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
A LuaLaTeX bundle for writing and rendering numerical models (Euler-
integrated dynamical systems) directly inside LaTeX documents, aimed at
physics teaching material. The bundle contains numodel (the modelling
engine with stock-and-flow diagrams) and numodel-plot (a PGFPlots
styling layer that auto-sizes plots to whole-number tick intervals).

