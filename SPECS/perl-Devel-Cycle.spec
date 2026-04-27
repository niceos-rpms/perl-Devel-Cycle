Name:           perl-Devel-Cycle
Version:        1.12
Release:        1%{?dist}
BuildArch:      noarch

Summary:        Find memory cycles in objects
Summary(ru):    Поиск циклических ссылок в объектах

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Devel-Cycle
Source0:        https://cpan.metacpan.org/modules/by-module/Devel/Devel-Cycle-%{version}.tar.gz

Patch0:         https://src.fedoraproject.org/rpms/perl-Devel-Cycle/raw/rawhide/f/Devel-Cycle-1.11-512.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  coreutils
BuildRequires:  findutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

BuildRequires:  perl(Carp)
BuildRequires:  perl(constant)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(PadWalker) >= 1.0
BuildRequires:  perl(Scalar::Util)
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

BuildRequires:  perl(overload)
BuildRequires:  perl(Test::More)

Requires:       perl(PadWalker) >= 1.0

%description
This is a simple developer's tool for finding circular references in objects and
other types of references. Because of Perl's reference-count based memory
management, circular references will cause memory leaks.

%description -l ru
Devel::Cycle — простой инструмент разработчика для поиска циклических ссылок в
объектах и других ссылках. Поскольку управление памятью Perl основано на
подсчёте ссылок (reference counting), циклические ссылки не освобождаются и
приводят к утечкам памяти.

%prep
%setup -n Devel-Cycle-%{version}

# RU: Исторический патч совместимости (Perl 5.12); оставляем для стабильности.
# EN: Historical compatibility patch (Perl 5.12); kept for stability.
%patch -P0 -p1

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
rm -rf %{buildroot}

# RU: Для ExtUtils::MakeMaker корректно использовать pure_install + DESTDIR.
# EN: For ExtUtils::MakeMaker, pure_install + DESTDIR is the correct install method.
%{__make} pure_install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%doc Changes README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.12-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
