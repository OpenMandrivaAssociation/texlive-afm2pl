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
Requires(pre):	texlive-tlpkg
Requires:	texlive(afm2pl.bin)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Program home page: https://tex.aanhet.net/afm2pl/

%prep
%setup -q -c -a1
rm -rf tlpkg
if [ -d RELOC ]; then
	cp -a RELOC/. .
	rm -rf RELOC
fi

%build

%install
mkdir -p %{buildroot}%{_datadir}/texmf-dist
# Flat tlnet layout: tex/ doc/ source/ fonts/ ... -> texmf-dist/
if [ -d texmf-dist ]; then
	cp -a texmf-dist/. %{buildroot}%{_datadir}/texmf-dist/
elif [ -d texmf ]; then
	mkdir -p %{buildroot}%{_datadir}/texmf
	cp -a texmf/. %{buildroot}%{_datadir}/texmf/
else
	for d in * .[!.]* ..?*; do
		[ -e "$d" ] || continue
		case "$d" in tlpkg|RELOC) continue ;; esac
		cp -a "$d" %{buildroot}%{_datadir}/texmf-dist/
	done
fi
rm -rf %{buildroot}%{_datadir}/texmf-dist/tlpkg

%files
%dir %{_datadir}/texmf-dist
%dir %{_datadir}/texmf-dist/texmf-dist
%dir %{_datadir}/texmf-dist/texmf-dist/doc
%dir %{_datadir}/texmf-dist/texmf-dist/fonts
%dir %{_datadir}/texmf-dist/texmf-dist/tex
%dir %{_datadir}/texmf-dist/texmf-dist/doc/man
%dir %{_datadir}/texmf-dist/texmf-dist/fonts/enc
%dir %{_datadir}/texmf-dist/texmf-dist/fonts/lig
%dir %{_datadir}/texmf-dist/texmf-dist/tex/fontinst
%dir %{_datadir}/texmf-dist/texmf-dist/doc/man/man1
%dir %{_datadir}/texmf-dist/texmf-dist/fonts/enc/dvips
%dir %{_datadir}/texmf-dist/texmf-dist/fonts/lig/afm2pl
%dir %{_datadir}/texmf-dist/texmf-dist/tex/fontinst/afm2pl
%dir %{_datadir}/texmf-dist/texmf-dist/fonts/enc/dvips/afm2pl
%doc %{_datadir}/texmf-dist/texmf-dist/doc/man/man1/afm2pl.1
%doc %{_datadir}/texmf-dist/texmf-dist/doc/man/man1/afm2pl.man1.pdf
%{_datadir}/texmf-dist/texmf-dist/fonts/enc/dvips/afm2pl/afm2pl-ot1.enc
%{_datadir}/texmf-dist/texmf-dist/fonts/enc/dvips/afm2pl/afm2pl-ot1ital.enc
%{_datadir}/texmf-dist/texmf-dist/fonts/enc/dvips/afm2pl/afm2pl-ot1tt.enc
%{_datadir}/texmf-dist/texmf-dist/fonts/enc/dvips/afm2pl/afm2pl-texnanlc.enc
%{_datadir}/texmf-dist/texmf-dist/fonts/enc/dvips/afm2pl/afm2pl-texnanuc.enc
%{_datadir}/texmf-dist/texmf-dist/fonts/lig/afm2pl/accents.lig
%{_datadir}/texmf-dist/texmf-dist/fonts/lig/afm2pl/bound.lig
%{_datadir}/texmf-dist/texmf-dist/fonts/lig/afm2pl/default.lig
%{_datadir}/texmf-dist/texmf-dist/fonts/lig/afm2pl/defpost.lig
%{_datadir}/texmf-dist/texmf-dist/fonts/lig/afm2pl/defpre.lig
%{_datadir}/texmf-dist/texmf-dist/fonts/lig/afm2pl/forge.lig
%{_datadir}/texmf-dist/texmf-dist/fonts/lig/afm2pl/ligtex.lig
%{_datadir}/texmf-dist/texmf-dist/tex/fontinst/afm2pl/README
%{_datadir}/texmf-dist/texmf-dist/tex/fontinst/afm2pl/ly1.etx
%{_datadir}/texmf-dist/texmf-dist/tex/fontinst/afm2pl/ly1c.etx
%{_datadir}/texmf-dist/texmf-dist/tex/fontinst/afm2pl/makesc8y.tex
