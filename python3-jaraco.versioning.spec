#
# Conditional build:
%bcond_without	doc	# API documentation
%bcond_without	tests	# unit tests

Summary:	More sophisticated version manipulation (than packaging)
Summary(pl.UTF-8):	Bardziej wyszukane (niż w packaging) operacje na wersji
Name:		python3-jaraco.versioning
Version:	1.1.0
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/jaraco-versioning/
Source0:	https://files.pythonhosted.org/packages/source/j/jaraco-versioning/jaraco.versioning-%{version}.tar.gz
# Source0-md5:	23167140ba60d1c8efdfbd01a67e720d
URL:		https://pypi.org/project/jaraco.versioning/
BuildRequires:	python3-build
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.7
BuildRequires:	python3-setuptools >= 1:56
BuildRequires:	python3-setuptools_scm >= 3.4.1
%if %{with tests}
BuildRequires:	python3-packaging
BuildRequires:	python3-pytest >= 6
# lint
#BuildRequires:	python3-pytest-black >= 0.3.7
#BuildRequires:	python3-pytest-checkdocs >= 2.4
#BuildRequires:	python3-pytest-enabler >= 1.3
#BuildRequires:	python3-pytest-mypy >= 0.9.1
#BuildRequires:	python3-pytest-ruff
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
%if %{with doc}
BuildRequires:	python3-furo
BuildRequires:	python3-jaraco.packaging >= 9
BuildRequires:	python3-rst.linker >= 1.9
#BuildRequires:	python3-sphinx.lint
BuildRequires:	sphinx-pdg-3 >= 3.5
%endif
Requires:	python3-modules >= 1:3.7
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
More sophisticated version manipulation (than packaging).

%description -l pl.UTF-8
Bardziej wyszukane (niż w packaging) operacje na wersji.

%package apidocs
Summary:	API documentation for Python jaraco.versioning module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona jaraco.versioning
Group:		Documentation

%description apidocs
API documentation for Python jaraco.versioning module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona jaraco.versioning.

%prep
%setup -q -n jaraco.versioning-%{version}

%build
%py3_build_pyproject

%if %{with tests}
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
%{__python3} -m pytest tests
%endif

%if %{with doc}
PYTHONPATH=$(pwd) \
sphinx-build-3 -b html docs docs/_build/html
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGES.rst LICENSE README.rst
%{py3_sitescriptdir}/jaraco/versioning.py
%{py3_sitescriptdir}/jaraco/__pycache__/versioning.cpython-*.py[co]
%{py3_sitescriptdir}/jaraco_versioning-%{version}.dist-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/{_static,*.html,*.js}
%endif
