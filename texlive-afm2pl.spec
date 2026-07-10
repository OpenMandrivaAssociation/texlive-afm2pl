%global tl_name afm2pl
%global tl_revision 71515

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	convert AFM to TeX property list (.pl) metrics
Group:		Publishing
URL:		https://www.ctan.org/pkg/afm2pl
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/afm2pl.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/afm2pl.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Requires:	texlive(afm2pl.bin)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Program home page: https://tex.aanhet.net/afm2pl/

