%define module flit-scm
%define oname flit_scm

Name:		python-flit-scm
Version:	1.7.0
Release:	2
Summary:	A PEP 518 build backend that uses setuptools_scm and flit
License:	MIT
Group:		Development/Python
URL:		https://gitlab.com/WillDaSilva/flit_scm
Source0:	https://files.pythonhosted.org/packages/source/f/%{module}/%{oname}-%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildSystem:	python
BuildArch:	noarch
BuildRequires:	python
BuildRequires:	python%{pyver}dist(flit-core) >= 3.5
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools-scm) >= 6.4
BuildRequires:	python%{pyver}dist(wheel)
Requires:	python%{pyver}dist(flit-core) >= 3.5

%description
A PEP 518 build backend that uses setuptools_scm to generate a version file
from your version control system, then flit to build the package.

%build -p
# The sdist is not a git checkout, so the versioning backend needs the version.
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}

%files
%doc README.md
%license LICENSE
%{python_sitelib}/%{oname}
%{python_sitelib}/%{oname}-%{version}.dist-info
