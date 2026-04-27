%define srcname sphinxcontrib-applehelp

Name:           python3-sphinxcontrib-applehelp
Version:        2.0.0
Release:        1%{?dist}
Summary:        Sphinx extension for building Apple Help documentation
Summary(ru):    Расширение Sphinx для создания документации в формате Apple Help

License:        MIT
URL:            https://pypi.org/project/sphinxcontrib-applehelp
Source0:        https://files.pythonhosted.org/packages/source/s/sphinxcontrib-applehelp/sphinxcontrib_applehelp-2.0.0.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

Requires:       python3

Provides:       python%{python3_version}dist(%{srcname})

%description
sphinxcontrib-applehelp is a Sphinx extension that provides the applehelp
builder for generating Apple Help documentation output, suitable for use with
help viewers on macOS.

%description -l ru
sphinxcontrib-applehelp — расширение для Sphinx, предоставляющее сборщик
applehelp для генерации документации в формате Apple Help, подходящей для
использования в системах просмотра справки macOS.

%prep
%autosetup -p1 -n sphinxcontrib_applehelp-%{version}

%build
pip3 wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
pip3 install --ignore-installed --no-deps --root=%{buildroot} --no-index --no-user --find-links=dist sphinxcontrib-applehelp
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%files
%doc README.rst
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2.0.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
