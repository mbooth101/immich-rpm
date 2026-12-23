%global pypi_name onnx_ir

Name:           python-%{pypi_name}
Version:        1.2.0
Release:        1%{?dist}
Summary:        Efficient in-memory representation for ONNX

License:        Apache-2.0
URL:            https://github.com/onnx/ir-py
Source:         %{pypi_source %{pypi_name}}

BuildArch:      noarch
BuildRequires:  python3-devel

%global _description %{expand:
An in-memory IR that supports the full ONNX spec, designed for graph
construction, analysis and transformation.}

%description %_description

%package -n     python3-%{pypi_name}
Summary:        %{summary}

%description -n python3-%{pypi_name} %_description

%prep
%autosetup -p1 -n %{pypi_name}-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{pypi_name}

%check
%pyproject_check_import

%files -n python3-%{pypi_name} -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
* Wed Dec 23 2026 Mat Booth <mat.booth@gmail.com> - 1.2.0-1
- Initial package
